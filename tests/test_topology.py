from pathlib import Path

import numpy as np

from la_eaaco.topology import load_matpower_topology


ROOT = Path(__file__).resolve().parents[1]


def test_case118_dimensions_and_candidates():
    topology = load_matpower_topology(ROOT / "data/case118.m", "case118", 31.2)
    assert len(topology.bus_ids) == 118
    assert len(topology.candidates) == 54
    assert topology.distances.shape == (118, 118)
    assert np.isfinite(topology.distances).all()
    finite = topology.distances[topology.distances > 0]
    assert np.isclose(finite.mean(), 31.2)


def test_case300_dimensions_and_candidates():
    topology = load_matpower_topology(ROOT / "data/case300.m", "case300", 58.9)
    assert len(topology.bus_ids) == 300
    assert len(topology.candidates) == 69

