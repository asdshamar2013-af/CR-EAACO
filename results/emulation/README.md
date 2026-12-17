Packet-level check (ns-3 3.44, Python bindings), 2026-11-02. Mininet was not possible on RunPod:
the probe (tools/mininet_probe.sh, branch r/mininet-probe) found no CAP_NET_ADMIN / CAP_SYS_ADMIN,
no veth or network namespaces and no openvswitch module. Model: src/la_eaaco/cr_emulation.py.
Cases: GEANT, Deltacom, Ion, case118; K = 5; blind seeds 1000-1004; placements selected in the
blind study by CR2-no-fswap, MOEA/D, NSGA-II, SA-RF and LA-EAACO (published objectives);
scenarios = normal operation + steady state after each single controller failure (600 runs).
Controller service time 0.2 ms, 60% utilisation when evenly loaded in normal operation, capacity
not re-provisioned after failure; link delays = model link costs (IEEE: reactance surrogate).
