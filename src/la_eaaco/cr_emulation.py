"""Packet-level check of selected placements in ns-3 (stage 5 fallback; Mininet unavailable).

Each network node sends UDP control messages (200 B, OpenFlow packet-in size) to its controller
at a rate proportional to its mean demand. Links: point-to-point, 1 Gbit/s, propagation delay =
the model's link cost (ms); routes = shortest delay (interface metric = delay in us). Each
controller is an access link with a fixed service time of 0.2 ms per message, provisioned so that
an evenly loaded controller in normal operation (K controllers) is 60% busy; message rates are
scaled to that operating point. Capacity is NOT re-provisioned after a failure, so uneven or
post-failure loads appear as queueing delay or loss. Scenarios: normal operation, and,
for every controller c, steady state after c fails and its nodes move to their backups (CR
methods: the planned backup b(i), or the nearest surviving controller when b(i) = -1; published
methods: the nearest surviving controller). Failure detection is not simulated: it adds the same
constant to every method.

python -m la_eaaco.cr_emulation --out results/emulation
"""
from __future__ import annotations

import argparse, csv, math, os
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

PKT_BYTES = 200
SERVICE_S = 0.0002          # controller service time per message
TARGET_UTIL = 0.60
SIM_START, SIM_STOP, SIM_END = 0.2, 2.2, 3.0


def edge_list(net: str):
    """(u, v, delay_ms) consistent with the distance matrix used by the CR model."""
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import shortest_path
    from .cr_topology import IEEE_TARGETS, MS_PER_KM, SNDLIB, ZOO, _haversine, _impute, _read_sndlib, _read_zoo
    from .topology import parse_matpower_matrix
    if net in IEEE_TARGETS:
        text = Path("data", f"{net}.m").read_text()
        bus = parse_matpower_matrix(text, "bus"); branch = parse_matpower_matrix(text, "branch")
        idx = {int(b): i for i, b in enumerate(bus[:, 0].astype(int))}
        n = len(idx); best = {}
        for row in branch:
            if int(row[10]) != 1:
                continue
            i, j = sorted((idx[int(row[0])], idx[int(row[1])]))
            c = max(abs(float(row[3])), 1e-4)
            best[(i, j)] = min(best.get((i, j), np.inf), c)
        rows = [i for i, j in best] + [j for i, j in best]
        cols = [j for i, j in best] + [i for i, j in best]
        vals = list(best.values()) * 2
        d = shortest_path(csr_matrix((vals, (rows, cols)), shape=(n, n)), directed=False)
        scale = IEEE_TARGETS[net] / float(d[np.isfinite(d) & (d > 0)].mean())
        return n, [(i, j, c * scale) for (i, j), c in best.items()]
    import networkx as nx
    g, pos = _read_zoo(Path("data", ZOO[net])) if net in ZOO else _read_sndlib(Path("data", SNDLIB[net]))
    g = g.subgraph(max(nx.connected_components(g), key=len)).copy()
    pos = _impute(g, pos)
    nodes = sorted(g.nodes, key=str); index = {v: i for i, v in enumerate(nodes)}
    return len(nodes), [(index[u], index[v], max(_haversine(pos[u], pos[v]) * MS_PER_KM, 0.01)) for u, v in g.edges]


def simulate(n, edges, sites, assign, demand, pkt_per_demand, ctrl_rate):
    """One steady-state scenario. sites: controller node ids in use; assign[i] = index into sites."""
    from ns import ns
    nodes = ns.NodeContainer(); nodes.Create(n)
    ctrl = ns.NodeContainer(); ctrl.Create(len(sites))
    ns.InternetStackHelper().Install(nodes); ns.InternetStackHelper().Install(ctrl)
    addr = ns.Ipv4AddressHelper(); addr.SetBase(ns.Ipv4Address("10.0.0.0"), ns.Ipv4Mask("255.255.255.252"))
    p2p = ns.PointToPointHelper()
    p2p.SetDeviceAttribute("DataRate", ns.StringValue("1Gbps"))
    owner = {}

    def link(a, b, delay_ms, rate=None):
        p2p.SetChannelAttribute("Delay", ns.TimeValue(ns.MicroSeconds(max(1, int(round(delay_ms * 1000))))))
        if rate:
            p2p.SetDeviceAttribute("DataRate", ns.StringValue(f"{int(rate)}bps"))
        nc = ns.NodeContainer(); nc.Add(a); nc.Add(b)
        d = p2p.Install(nc); ifc = addr.Assign(d); addr.NewNetwork()
        if rate:
            p2p.SetDeviceAttribute("DataRate", ns.StringValue("1Gbps"))
        metric = max(1, int(round(delay_ms * 1000)))
        for k in range(2):
            ipv4, ii = ifc.Get(k)
            ipv4.SetMetric(ii, metric)
        return ifc

    for u, v, dl in edges:
        ifc = link(nodes.Get(u), nodes.Get(v), dl)
        owner[str(ifc.GetAddress(0))] = u; owner[str(ifc.GetAddress(1))] = v
    rate = ctrl_rate
    ctrl_addr = []
    for k, s in enumerate(sites):
        ifc = link(nodes.Get(int(s)), ctrl.Get(k), 0.01, rate)
        owner[str(ifc.GetAddress(0))] = int(s)
        ctrl_addr.append(ifc.GetAddress(1))
    ns.Ipv4GlobalRoutingHelper.PopulateRoutingTables()
    for k in range(len(sites)):
        sa = ns.UdpServerHelper(9).Install(ctrl.Get(k)); sa.Start(ns.Seconds(0.0))
    rng = np.random.default_rng(7)
    for i in range(n):
        rate_i = pkt_per_demand * float(demand[i])
        cl = ns.UdpClientHelper(ctrl_addr[int(assign[i])].ConvertTo(), 9)
        cl.SetAttribute("MaxPackets", ns.UintegerValue(10**7))
        cl.SetAttribute("Interval", ns.TimeValue(ns.Seconds(1.0 / rate_i)))
        cl.SetAttribute("PacketSize", ns.UintegerValue(PKT_BYTES))
        app = cl.Install(nodes.Get(i))
        app.Start(ns.Seconds(SIM_START + float(rng.uniform(0, 1.0 / rate_i)))); app.Stop(ns.Seconds(SIM_STOP))
    fmh = ns.FlowMonitorHelper(); mon = fmh.InstallAll()
    ns.Simulator.Stop(ns.Seconds(SIM_END)); ns.Simulator.Run()
    mon.CheckForLostPackets()
    cls = fmh.GetClassifier()
    delay = np.full(n, np.nan); loss = np.zeros(n); sent = np.zeros(n)
    for fid, st in mon.GetFlowStats():
        t = cls.FindFlow(fid)
        src = owner.get(str(t.sourceAddress))
        if src is None:
            continue
        sent[src] += st.txPackets; loss[src] += st.txPackets - st.rxPackets
        if st.rxPackets:
            delay[src] = st.delaySum.GetSeconds() / st.rxPackets * 1000.0
    ns.Simulator.Destroy()
    return delay, loss, sent


def assignments(net, k, seed, method, controllers):
    from .cr_model import CAPACITY_FACTOR, evaluate
    from .cr_pilot2 import instance
    from .objectives import capacity_repair_fast
    inst = instance("data", net, k, seed)
    bus_to_idx = {int(b): i for i, b in enumerate(inst.topology.bus_ids)}
    sites = np.sort(np.array([bus_to_idx[int(x)] for x in str(controllers).split(";")]))
    d = inst.topology.distances[:, sites]
    if method.endswith("(published objectives)"):
        a = np.argmin(d, axis=1)
        a = capacity_repair_fast(inst.topology, sites, inst.traffic, a, CAPACITY_FACTOR)
        b = np.full(len(a), -1)          # published rule: nearest surviving controller
    else:
        ev = evaluate(inst, sites, True)
        a, b = ev.primary, ev.backup
    return inst, sites, a, b


def run_case(args):
    net, k, seed, method, controllers = args
    inst, sites, a, b = assignments(net, k, seed, method, controllers)
    n, edges = edge_list(net)
    assert n == len(inst.demand)
    rows = []
    scen = [("normal", None)] + [(f"fail{c}", c) for c in range(len(sites))]
    d = inst.topology.distances[:, sites]
    k_full = len(sites)
    pkt_per_demand = TARGET_UTIL / SERVICE_S * k_full / float(inst.demand.sum())
    ctrl_rate = PKT_BYTES * 8 / SERVICE_S          # bits/s that give the fixed service time
    for name, c in scen:
        if c is None:
            use, asg = sites, a.copy()
        else:
            keep = [j for j in range(len(sites)) if j != c]
            remap = {old: new for new, old in enumerate(keep)}
            asg = np.empty(len(a), dtype=int)
            for i in range(len(a)):
                if a[i] != c:
                    asg[i] = remap[a[i]]
                elif b[i] >= 0:
                    asg[i] = remap[b[i]]
                else:
                    asg[i] = remap[min(keep, key=lambda j: d[i, j])]
            use = sites[keep]
        delay, loss, sent = simulate(n, edges, use, asg, inst.demand, pkt_per_demand, ctrl_rate)
        ok = np.nan_to_num(delay, nan=np.inf) <= inst.deadline
        prot = inst.cls == 0
        w = inst.wl
        rows.append({"network": net, "K": k, "seed": seed, "algorithm": method, "scenario": name,
                     "cw_delay_ms": float(np.nansum(w * delay) / w[~np.isnan(delay)].sum()),
                     "p95_delay_ms": float(np.nanpercentile(delay, 95)),
                     "loss_rate": float(loss.sum() / max(1.0, sent.sum())),
                     "cw_deadline_met": float(w[ok].sum() / w.sum()),
                     "protection_deadline_met": float(inst.demand[prot & ok].sum() / inst.demand[prot].sum()),
                     "max_ctrl_share": float(np.bincount(asg, weights=inst.demand, minlength=len(use)).max() / inst.demand.sum() * len(use))})
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/emulation")
    ap.add_argument("--networks", default="GEANT,Deltacom,Ion,case118")
    ap.add_argument("--k", type=int, default=5)
    ap.add_argument("--seeds", default="1000,1001,1002,1003,1004")
    ap.add_argument("--methods", default="CR2-no-fswap,MOEA/D,NSGA-II,SA-RF,LA-EAACO (published objectives)")
    ap.add_argument("--workers", type=int, default=os.cpu_count())
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    cr = pd.read_csv("results/blind/cr_runs.csv"); cr = cr[cr.budget == 1000]
    pub = pd.read_csv("results/blind/published_runs.csv")
    pub["algorithm"] = pub.algorithm + " (published objectives)"
    sel = pd.concat([cr, pub])
    jobs = []
    for net in a.networks.split(","):
        for s in map(int, a.seeds.split(",")):
            for m in a.methods.split(","):
                r = sel[(sel.network == net) & (sel.K == a.k) & (sel.seed == s) & (sel.algorithm == m)]
                if len(r):
                    jobs.append((net, a.k, s, m, r.iloc[0].controllers))
    rows = []
    with ProcessPoolExecutor(a.workers, max_tasks_per_child=1) as ex:
        for i, rr in enumerate(ex.map(run_case, jobs), 1):
            rows += rr
            print(f"{i}/{len(jobs)}", flush=True)
    pd.DataFrame(rows).to_csv(out / "emulation_runs.csv", index=False)


if __name__ == "__main__":
    main()
