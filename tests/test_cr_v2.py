import numpy as np

from la_eaaco.cr_model import CAPACITY_FACTOR, CRInstance, CRProblem, evaluate
from la_eaaco.cr_search import archive_of, make
from la_eaaco.cr_topology import load_network, traffic_v2


def _inst(net="case118", k=5, seed=0):
    t = load_network("data", net)
    return CRInstance(t, traffic_v2(t, seed), k, version=2)


def test_traffic_v2_mean_demand_depends_on_seed():
    t = load_network("data", "case118")
    a, b = traffic_v2(t, 1).mean(axis=0), traffic_v2(t, 2).mean(axis=0)
    assert not np.allclose(a, b)


def test_zoo_networks_match_published_sizes():
    sizes = {n: len(load_network("data", n).bus_ids) for n in ["Abilene", "GEANT", "HiberniaGlobal", "Deltacom", "Ion"]}
    assert sizes == {"Abilene": 11, "GEANT": 22, "HiberniaGlobal": 55, "Deltacom": 113, "Ion": 125}


def test_lp_decoder_respects_ceiling_and_backups_are_valid():
    inst = _inst()
    rng = np.random.default_rng(0)
    for _ in range(5):
        s = np.sort(rng.choice(inst.topology.candidates, inst.k, replace=False))
        e = evaluate(inst, s)
        loads = np.bincount(e.primary, weights=inst.demand, minlength=inst.k)
        ceiling = CAPACITY_FACTOR * inst.demand.sum() / inst.k
        assert e.cv == 0.0 or loads.max() > ceiling
        ok = e.backup >= 0
        assert np.all(e.backup[ok] != e.primary[ok])
        d = inst.topology.distances[:, s]
        assert np.all(d[np.flatnonzero(ok), e.backup[ok]] <= inst.deadline[ok] + 1e-9)


def test_lp_decoder_not_worse_than_greedy():
    inst = _inst()
    rng = np.random.default_rng(1)
    for _ in range(5):
        s = np.sort(rng.choice(inst.topology.candidates, inst.k, replace=False))
        lp = evaluate(inst, s)
        inst.version = 1
        greedy = evaluate(inst, s)
        inst.version = 2
        if lp.cv == 0.0 and greedy.cv == 0.0:
            assert lp.cw_latency <= greedy.cw_latency + 1e-9


def test_cr2_respects_budget_and_returns_feasible_archive():
    inst = _inst("GEANT", 3)
    p = CRProblem(inst, 120)
    make("CR2").optimize(p, 7)
    assert p.used == 120
    assert len(archive_of(p)) >= 1
