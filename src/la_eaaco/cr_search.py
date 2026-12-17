"""Search methods for the CR model: CR-EAACO, LA-EAACO search, random search, pymoo MOEAs."""
from __future__ import annotations

import time
from dataclasses import dataclass, replace

import numpy as np

from .cr_model import CAPACITY_FACTOR, CRProblem, EPS, hv_scale

COMPROMISE_WEIGHTS = np.array([3.0, 1.0, 2.0])


def nondominated(F: np.ndarray) -> np.ndarray:
    F = np.asarray(F, float)
    keep = np.ones(len(F), bool)
    for i in range(len(F)):
        if not keep[i]:
            continue
        dom = np.all(F <= F[i] + 1e-12, axis=1) & np.any(F < F[i] - 1e-12, axis=1)
        if dom.any():
            keep[i] = False
    return keep


def archive_of(problem: CRProblem, upto: int | None = None):
    """Constrained archive: non-dominated feasible solutions (cv = 0); if none is
    feasible, the least-violating solutions. `upto` keeps the first evaluations only."""
    uniq = {}
    for ev in problem.history[:upto]:
        uniq.setdefault(tuple(ev.placement), ev)
    evs = list(uniq.values())
    feas = [e for e in evs if e.cv <= 1e-12]
    if feas:
        evs = feas
    else:
        low = min(e.cv for e in evs)
        evs = [e for e in evs if e.cv <= low + 1e-12]
    F = np.stack([e.objectives for e in evs])
    m = nondominated(F)
    return [e for e, k in zip(evs, m) if k]


def select_compromise(problem: CRProblem, archive):
    """Common final-selection rule for every method (fixed block normalisation)."""
    G = np.stack([e.objectives for e in archive]) / hv_scale(problem.inst)
    s = G @ COMPROMISE_WEIGHTS
    i = min(range(len(archive)), key=lambda j: (float(s[j]), tuple(archive[j].placement)))
    return archive[i]


# --------------------------------------------------------------------------------------
@dataclass(frozen=True)
class CRConfig:
    crit_heuristic: bool = True      # criticality-weighted closeness heuristic
    coverage_seeds: bool = True      # weighted-median + critical double-coverage seeds
    failure_move: bool = True        # failure-guided swap in local search
    trails: int = 3
    beta: float = 2.4
    tau_min: float = 0.05
    tau_max: float = 5.0
    ls_interval: int = 5
    stagnation: int = 60
    reinforce_interval: int = 100
    reinforce_strength: float = 0.10
    prescreen: int = 0               # v2: ants built per step, best by a decoder-free proxy is evaluated
    fswap_always: bool = False       # v2: failure-guided swap on every local-search step


LA_SEARCH = CRConfig(crit_heuristic=False, coverage_seeds=False, failure_move=False)


class CREAACO:
    name = "CR-EAACO"

    def __init__(self, config: CRConfig = CRConfig(), name: str | None = None):
        self.c = config
        if name:
            self.name = name

    # -- heuristics and seeds ---------------------------------------------------------
    def _heuristic(self, P: CRProblem) -> np.ndarray:
        d = P.inst.topology.distances[:, P.inst.topology.candidates]
        if self.c.crit_heuristic:
            score = (P.inst.wl[:, None] * d).sum(axis=0) / P.inst.W
        else:
            score = d.mean(axis=0)
        h = 1.0 / (score + EPS)
        return h / h.sum()

    def _greedy_median(self, P: CRProblem, h: np.ndarray, weighted: bool) -> np.ndarray:
        cand = P.inst.topology.candidates
        d = P.inst.topology.distances[:, cand]
        wv = P.inst.wl if weighted else np.ones(len(d))
        chosen = [int(np.argmax(h))]
        while len(chosen) < P.inst.k:
            near = d[:, chosen].min(axis=1)
            gain = (wv[:, None] * np.maximum(0.0, near[:, None] - d)).sum(axis=0)
            gain[chosen] = -np.inf
            chosen.append(int(np.argmax(gain)))
        return cand[np.array(chosen)]

    def _farthest(self, P: CRProblem, h: np.ndarray) -> np.ndarray:
        cand = P.inst.topology.candidates
        dc = P.inst.topology.distances[np.ix_(cand, cand)]
        chosen = [int(np.argmax(h))]
        while len(chosen) < P.inst.k:
            sep = dc[:, chosen].min(axis=1)
            sep[chosen] = -np.inf
            chosen.append(int(np.argmax(sep)))
        return cand[np.array(chosen)]

    def _double_cover(self, P: CRProblem) -> np.ndarray:
        """Greedy max of criticality-weighted demand covered twice within its deadline."""
        cand = P.inst.topology.candidates
        cover = P.inst.topology.distances[:, cand] <= P.inst.deadline[:, None]
        count = np.zeros(len(cover), int)
        chosen: list[int] = []
        while len(chosen) < P.inst.k:
            gain = (P.inst.wl[:, None] * cover * (count < 2)[:, None]).sum(axis=0).astype(float)
            # tie-break toward weighted closeness
            gain += 1e-9 * self._h[np.arange(len(cand))]
            gain[chosen] = -np.inf
            j = int(np.argmax(gain))
            chosen.append(j)
            count += cover[:, j]
        return cand[np.array(chosen)]

    # -- construction -----------------------------------------------------------------
    def _sample(self, rng, tau, h, unavailable):
        p = tau * np.power(h, self.c.beta)
        if unavailable:
            p[list(unavailable)] = 0.0
        s = p.sum()
        if s <= 0:
            free = [i for i in range(len(p)) if i not in unavailable]
            return int(rng.choice(free))
        return int(rng.choice(len(p), p=p / s))

    def _construct(self, rng, tau, h, k):
        sel: set[int] = set()
        while len(sel) < k:
            sel.add(self._sample(rng, tau, h, sel))
        return sel

    def _failure_swap(self, P: CRProblem, center, pos_of):
        """Add the site that best re-covers the demand stranded under failure; drop the
        site whose removal least raises criticality-weighted primary cost."""
        inst = P.inst
        cand = inst.topology.candidates
        d = inst.topology.distances
        stranded = center.backup < 0
        if not stranded.any():
            return None
        cur = list(center.placement)
        gain = (inst.wl[stranded][:, None] * (d[np.ix_(np.flatnonzero(stranded), cand)]
                                               <= inst.deadline[stranded][:, None])).sum(axis=0).astype(float)
        gain[[pos_of[int(s)] for s in cur]] = -np.inf
        if not np.isfinite(gain).any() or gain.max() <= 0:
            return None
        add = int(np.argmax(gain))
        dS = d[:, cur]
        base = (inst.wl * dS.min(axis=1)).sum()
        loss = []
        for r in range(len(cur)):
            rest = np.delete(dS, r, axis=1)
            rest = np.minimum(rest.min(axis=1), d[:, cand[add]])
            loss.append((inst.wl * rest).sum() - base)
        drop = int(np.argmin(loss))
        new = [pos_of[int(s)] for s in cur]
        new[drop] = add
        return set(new)

    def _proxy(self, P: CRProblem, sites: np.ndarray, objective: int) -> float:
        """Decoder-free estimate of one objective (not charged to the budget): nearest-site
        weighted latency, nearest-assignment load spread, or weighted demand with fewer
        than two on-time sites."""
        inst = P.inst
        d = inst.topology.distances[:, sites]
        if objective == 0:
            return float((inst.wl * d.min(axis=1)).sum() / inst.W)
        if objective == 1:
            loads = np.bincount(np.argmin(d, axis=1), weights=inst.demand, minlength=len(sites))
            return float(loads.std())
        on_time = (d <= inst.deadline[:, None]).sum(axis=1)
        return float(inst.wl[on_time < 2].sum() / inst.W)

    # -- main loop --------------------------------------------------------------------
    def optimize(self, P: CRProblem, seed: int):
        c = self.c
        rng = np.random.default_rng(seed)
        inst = P.inst
        cand = inst.topology.candidates
        k = inst.k
        pos_of = {int(s): i for i, s in enumerate(cand)}
        h = self._heuristic(P)
        self._h = h
        tau = np.ones((c.trails, len(cand)))
        lt = inst.topology.latency_target_ms
        best, last_imp, best_at = np.inf, 0, 0
        archive: list = []
        recent: list = []
        t0 = time.perf_counter()

        def reg(positions, it):
            nonlocal best, last_imp, best_at
            ev = P(cand[np.array(sorted(positions))])
            recent.append(ev)
            if ev.guidance_score + 1e-12 < best:
                best, last_imp, best_at = ev.guidance_score, it, it
            return ev

        if c.coverage_seeds:
            seeds = [self._greedy_median(P, h, True), self._double_cover(P)]
        else:
            seeds = [self._greedy_median(P, h, False), self._farthest(P, h)]
        it = 0
        for s in seeds:
            it += 1
            reg({pos_of[int(x)] for x in s}, it)
        fswap_turn = False
        while not P.exhausted:
            it += 1
            active = (it - 1) % c.trails
            if it % c.ls_interval == 0:
                center = min(P.history, key=lambda e: (e.guidance_score, tuple(e.placement)))
                positions = None
                if c.failure_move and (fswap_turn or c.fswap_always):
                    positions = self._failure_swap(P, center, pos_of)
                fswap_turn = not fswap_turn
                if positions is None:
                    positions = [pos_of[int(s)] for s in center.placement]
                    out = int(rng.integers(k))
                    positions[out] = self._sample(rng, tau[active], h, set(positions))
                    positions = set(positions)
            else:
                if c.prescreen > 1:
                    ants = [self._construct(rng, tau[active], h, k) for _ in range(c.prescreen)]
                    scores = [self._proxy(P, cand[np.array(sorted(a))], active) for a in ants]
                    positions = ants[int(np.argmin(scores))]
                else:
                    positions = self._construct(rng, tau[active], h, k)
            ev = reg(positions, it)
            z = np.array([ev.cw_latency / lt, ev.load_imbalance / (inst.ideal_load + EPS),
                          ev.expected_unserved * 4.0])
            evap = 0.05 + 0.35 * min(1.0, float(z[1]))
            tau *= 1.0 - evap
            sel = [pos_of[int(s)] for s in ev.placement]
            obj = active if c.trails == 3 else 0
            tau[active, sel] += 1.0 / (k * (float(z[obj]) + 0.05))
            np.clip(tau, c.tau_min, c.tau_max, out=tau)
            if it % c.reinforce_interval == 0:
                block = recent[-c.reinforce_interval:]
                F = np.stack([e.objectives for e in block])
                nd = [e for e, m in zip(block, nondominated(F)) if m]
                inc = c.reinforce_strength / (k * max(1, len(nd)))
                for e in nd:
                    tau[:, [pos_of[int(s)] for s in e.placement]] += inc
                np.clip(tau, c.tau_min, c.tau_max, out=tau)
            if it - last_imp >= c.stagnation:
                tau.fill(1.0)
                last_imp = it
        return time.perf_counter() - t0, best_at


class RandomSearch:
    name = "Random"

    def optimize(self, P: CRProblem, seed: int):
        rng = np.random.default_rng(seed)
        cand = P.inst.topology.candidates
        t0 = time.perf_counter()
        while not P.exhausted:
            P(rng.choice(cand, P.inst.k, replace=False))
        return time.perf_counter() - t0, 0


# --------------------------------------------------------------------------------------
# pymoo MOEAs on a fixed-cardinality subset encoding (K distinct candidate positions)
def _pymoo_components(n_cand: int, k: int):
    from pymoo.core.crossover import Crossover
    from pymoo.core.mutation import Mutation
    from pymoo.core.sampling import Sampling
    from pymoo.core.duplicate import ElementwiseDuplicateElimination

    class SubsetSampling(Sampling):
        def _do(self, problem, n_samples, **kw):
            rng = kw.get("random_state") or np.random.default_rng()
            return np.array([np.sort(rng.choice(n_cand, k, replace=False)) for _ in range(n_samples)])

    class SubsetCrossover(Crossover):
        def __init__(self):
            super().__init__(2, 2)

        def _do(self, problem, X, **kw):
            rng = kw.get("random_state") or np.random.default_rng()
            _, n_m, _ = X.shape
            Y = np.empty_like(X)
            for m in range(n_m):
                a, b = set(X[0, m].astype(int)), set(X[1, m].astype(int))
                common, pool = a & b, list((a | b) - (a & b))
                for o in range(2):
                    child = set(common)
                    rng.shuffle(pool)
                    for g in pool:
                        if len(child) >= k:
                            break
                        child.add(int(g))
                    while len(child) < k:
                        child.add(int(rng.integers(n_cand)))
                    Y[o, m] = np.sort(list(child))
            return Y

    class SwapMutation(Mutation):
        def _do(self, problem, X, **kw):
            rng = kw.get("random_state") or np.random.default_rng()
            X = X.copy()
            for r in range(len(X)):
                if rng.random() < 0.9:
                    cur = set(X[r].astype(int))
                    out = int(rng.integers(k))
                    free = [g for g in range(n_cand) if g not in cur]
                    X[r, out] = rng.choice(free)
                    X[r] = np.sort(X[r])
            return X

    class Dup(ElementwiseDuplicateElimination):
        def is_equal(self, a, b):
            return np.array_equal(np.sort(a.X), np.sort(b.X))

    return SubsetSampling(), SubsetCrossover(), SwapMutation(), Dup()


class PymooMOEA:
    def __init__(self, name: str, pop: int = 20):
        self.name, self.pop = name, pop

    def optimize(self, P: CRProblem, seed: int):
        from pymoo.core.problem import Problem
        from pymoo.optimize import minimize
        from pymoo.termination.max_eval import MaximumFunctionCallTermination
        from pymoo.util.ref_dirs import get_reference_directions

        cand = P.inst.topology.candidates
        k = P.inst.k
        samp, cx, mut, dup = _pymoo_components(len(cand), k)
        scale = hv_scale(P.inst)

        penalty = self.name == "MOEA/D"      # pymoo's MOEA/D has no constraint handling

        class Prob(Problem):
            def __init__(self):
                super().__init__(n_var=k, n_obj=3, n_ieq_constr=0 if penalty else 1,
                                 xl=0, xu=len(cand) - 1, vtype=int)

            def _evaluate(self, X, out, *a, **kw):
                F, G = [], []
                for x in X:
                    if P.exhausted:
                        F.append(np.full(3, 1e9)); G.append([1e9])
                        continue
                    e = P(cand[np.asarray(x, int)])
                    F.append(e.objectives / scale + (10.0 * e.cv if penalty else 0.0)); G.append([e.cv - 1e-12])
                out["F"] = np.array(F)
                if not penalty:
                    out["G"] = np.array(G)

        if self.name == "NSGA-II":
            from pymoo.algorithms.moo.nsga2 import NSGA2
            alg = NSGA2(pop_size=self.pop, sampling=samp, crossover=cx, mutation=mut, eliminate_duplicates=dup)
        elif self.name == "SMS-EMOA":
            from pymoo.algorithms.moo.sms import SMSEMOA
            alg = SMSEMOA(pop_size=self.pop, sampling=samp, crossover=cx, mutation=mut, eliminate_duplicates=dup)
        elif self.name == "MOEA/D":
            from pymoo.algorithms.moo.moead import MOEAD
            ref = get_reference_directions("das-dennis", 3, n_partitions=5)   # 21 directions
            alg = MOEAD(ref, n_neighbors=7, prob_neighbor_mating=0.9, sampling=samp, crossover=cx, mutation=mut)
        else:
            raise ValueError(self.name)
        t0 = time.perf_counter()
        minimize(Prob(), alg, MaximumFunctionCallTermination(P.budget), seed=seed, verbose=False)
        rest = np.random.default_rng(seed + 1)
        while not P.exhausted:      # spend any unused budget on random samples
            P(rest.choice(cand, k, replace=False))
        return time.perf_counter() - t0, 0


class SurrogateRF:
    """Learned-surrogate baseline: ParEGO-style search with a random-forest surrogate.

    Each cycle draws a weight vector, scalarises the normalised objectives with the
    augmented Tchebycheff function (Knowles, 2006), fits a random forest on binary
    site-indicator features, and evaluates the `batch` unseen candidates with the lowest
    lower confidence bound (mean - kappa * std over trees). Candidates are 1-2-site
    mutations of the current best placements plus uniform random placements.
    Model fitting and prediction are not charged to the budget; true evaluations are.
    """

    name = "SA-RF"

    def __init__(self, n_init: int = 40, batch: int = 5, pool: int = 1000, trees: int = 50, kappa: float = 1.0):
        self.n_init, self.batch, self.pool, self.trees, self.kappa = n_init, batch, pool, trees, kappa

    def optimize(self, P: CRProblem, seed: int):
        from sklearn.ensemble import RandomForestRegressor
        from pymoo.util.ref_dirs import get_reference_directions

        rng = np.random.default_rng(seed)
        cand = P.inst.topology.candidates
        m, k = len(cand), P.inst.k
        scale = hv_scale(P.inst)
        weights = get_reference_directions("das-dennis", 3, n_partitions=5)
        rng.shuffle(weights)
        seen: set[tuple] = set()
        X, F = [], []

        def ev(pos):
            key = tuple(sorted(int(p) for p in pos))
            seen.add(key)
            e = P(cand[np.array(key)])
            x = np.zeros(m); x[list(key)] = 1.0
            X.append(x); F.append(e.objectives / scale)

        def rand_pos():
            return tuple(sorted(rng.choice(m, k, replace=False).tolist()))

        t0 = time.perf_counter()
        from math import comb as _comb
        # bug fix 2026-11-02 (blind run): cap the initial design by the number of distinct
        # placements; without it the loop never ends when C(m, k) < n_init (case14, K = 2-4)
        while len(seen) < min(self.n_init, P.budget, _comb(m, k)) and not P.exhausted:
            p = rand_pos()
            if p not in seen:
                ev(p)
        cycle = 0
        while not P.exhausted:
            if len(seen) >= _comb(m, k):          # every placement seen: nothing left to learn
                while not P.exhausted:
                    ev(rand_pos())
                break
            lam = weights[cycle % len(weights)] + 1e-3; cycle += 1
            G = np.array(F)
            s = np.max(lam * G, axis=1) + 0.05 * (G @ lam)
            model = RandomForestRegressor(n_estimators=self.trees, min_samples_leaf=2,
                                          random_state=int(rng.integers(2**31 - 1)), n_jobs=1)
            model.fit(np.array(X), s)
            best = np.argsort(s)[:10]
            pool: set[tuple] = set()
            tries = 0
            from math import comb
            if comb(m, k) <= 5 * self.pool:      # small space: enumerate every unseen placement
                from itertools import combinations
                pool = {c for c in combinations(range(m), k) if c not in seen}
                tries = 10**9
            while len(pool) < self.pool and tries < 5 * self.pool:
                tries += 1
                if tries % 2:
                    base = list(np.flatnonzero(X[int(rng.choice(best))]))
                    for _ in range(int(rng.integers(1, 3))):
                        free = [g for g in range(m) if g not in base]
                        if not free:
                            break
                        base[int(rng.integers(k))] = int(rng.choice(free))
                    p = tuple(sorted(base))
                else:
                    p = rand_pos()
                if len(set(p)) == k and p not in seen:
                    pool.add(p)
            if not pool:
                p = rand_pos(); ev(p); continue
            pool_l = list(pool)
            Xp = np.zeros((len(pool_l), m))
            for r, p in enumerate(pool_l):
                Xp[r, list(p)] = 1.0
            per_tree = np.stack([t.predict(Xp) for t in model.estimators_])
            lcb = per_tree.mean(axis=0) - self.kappa * per_tree.std(axis=0)
            for r in np.argsort(lcb)[: self.batch]:
                if P.exhausted:
                    break
                ev(pool_l[int(r)])
        return time.perf_counter() - t0, 0


CR2 = CRConfig(prescreen=16, fswap_always=True)     # adopted after dev-seed tuning (seeds 0-4)
CR2_ABLATIONS = {"CR2-no-prescreen": {"prescreen": 0}, "CR2-no-fswap": {"failure_move": False},
                 "CR2-no-heur": {"crit_heuristic": False}, "CR2-no-seeds": {"coverage_seeds": False}}


def make(name: str):
    if name in ("CR2", "CR2-plain-decoder"):
        return CREAACO(CR2, name="CR2")
    if name in CR2_ABLATIONS:
        return CREAACO(replace(CR2, **CR2_ABLATIONS[name]), name=name)
    if name == "SA-RF":
        return SurrogateRF()
    if name == "CR-EAACO":
        return CREAACO()
    if name == "LA-EAACO":
        return CREAACO(LA_SEARCH, name="LA-EAACO")
    if name == "Random":
        return RandomSearch()
    if name in ("NSGA-II", "SMS-EMOA", "MOEA/D"):
        return PymooMOEA(name)
    if name.startswith("CRv2"):     # CRv2-p<ants>[-fa]
        parts = name.split("-")
        kw = {"prescreen": int(parts[1][1:])}
        if "fa" in parts:
            kw["fswap_always"] = True
        return CREAACO(replace(CRConfig(), **kw), name=name)
    if name.startswith("CR-no-"):
        flag = {"CR-no-heur": "crit_heuristic", "CR-no-seeds": "coverage_seeds",
                "CR-no-fswap": "failure_move"}[name]
        return CREAACO(replace(CRConfig(), **{flag: False}), name=name)
    raise ValueError(name)
