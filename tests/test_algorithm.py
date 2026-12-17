from pathlib import Path

import numpy as np

from la_eaaco.algorithm import LAEAACO
from la_eaaco.config import TrafficConfig
from la_eaaco.objectives import strict_n_minus_one_resilience
from la_eaaco.topology import load_matpower_topology
from la_eaaco.traffic import generate_traffic
from la_eaaco.config import EvaluationConfig


ROOT = Path(__file__).resolve().parents[1]


def test_laeaaco_smoke_and_budget():
    topology = load_matpower_topology(ROOT / "data/case118.m", "case118", 31.2)
    traffic = generate_traffic(topology, 272, TrafficConfig())
    result = LAEAACO().optimize(topology, 2, traffic, seed=1234, evaluations=20)
    assert result.algorithm == "LA-EAACO"
    assert result.evaluations == 20
    assert len(result.placement) == 2
    assert set(result.placement).issubset(set(topology.candidates))
    assert len(result.archive) >= 1
    assert np.isfinite(result.evaluation.objectives).all()
    resilience = strict_n_minus_one_resilience(
        topology, result.placement, traffic, EvaluationConfig()
    )
    assert 0.0 <= resilience <= 1.0


def test_reproducible_placement_for_same_seed():
    topology = load_matpower_topology(ROOT / "data/case118.m", "case118", 31.2)
    traffic = generate_traffic(topology, 272, TrafficConfig())
    first = LAEAACO().optimize(topology, 3, traffic, seed=99, evaluations=15)
    second = LAEAACO().optimize(topology, 3, traffic, seed=99, evaluations=15)
    assert np.array_equal(first.placement, second.placement)
    assert np.allclose(first.evaluation.objectives, second.evaluation.objectives)

