from pathlib import Path

import numpy as np

from la_eaaco.config import load_config
from la_eaaco.objectives import capacity_repair, capacity_repair_fast, nearest_assignment
from la_eaaco.topology import load_matpower_topology
from la_eaaco.traffic import generate_traffic

ROOT = Path(__file__).resolve().parents[1]


def test_fast_repair_selects_identical_moves():
    config = load_config(ROOT / "config.yaml")
    topology = load_matpower_topology(ROOT / "data" / "case118.m", "case118", 31.2)
    rng = np.random.default_rng(7)
    for _ in range(60):
        k = int(rng.integers(2, 10))
        traffic = generate_traffic(topology, int(rng.integers(1_000_000)), config.traffic)
        placement = np.sort(rng.choice(topology.candidates, k, replace=False))
        start = nearest_assignment(topology, placement)
        slow = capacity_repair(topology, placement, traffic, start, 1.03)
        fast = capacity_repair_fast(topology, placement, traffic, start, 1.03)
        assert np.array_equal(slow, fast)
