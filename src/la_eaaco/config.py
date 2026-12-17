from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml


@dataclass(frozen=True)
class LAEAACOConfig:
    guidance_weights: tuple[float, float, float, float] = (0.55, 0.20, 0.15, 0.10)
    compromise_weights: tuple[float, float, float] = (3.0, 1.0, 0.5)
    capacity_factor: float = 1.03
    heuristic_beta: float = 2.4
    pheromone_min: float = 0.05
    pheromone_max: float = 5.0
    local_search_interval: int = 5
    stagnation_threshold: int = 60
    archive_reinforcement_interval: int = 100
    archive_reinforcement_strength: float = 0.10
    epsilon: float = 1e-12


@dataclass(frozen=True)
class EvaluationConfig:
    emergency_capacity_factor: float = 1.25
    recovery_deadline_fraction: float = 0.80
    hypervolume_samples: int = 12_000
    hypervolume_archive_limit: int = 200


@dataclass(frozen=True)
class TrafficConfig:
    intervals: int = 24
    amplitude: float = 0.30
    phase_noise_sd: float = 0.12


@dataclass(frozen=True)
class StudyConfig:
    topologies: tuple[str, ...] = ("case118", "case300")
    controller_counts: tuple[int, ...] = tuple(range(2, 10))
    blind_seeds: tuple[int, ...] = tuple(range(30, 40))
    evaluations: int = 500
    algorithms: tuple[str, ...] = (
        "Standard-ACO", "ACO-CP", "HACA", "IACO-LB", "PSO-CPP",
        "EAACO", "EAACO+", "EAACO++", "LA-EAACO",
    )
    latency_targets_ms: dict[str, float] = field(
        default_factory=lambda: {"case118": 31.2, "case300": 58.9}
    )
    traffic: TrafficConfig = field(default_factory=TrafficConfig)
    la_eaaco: LAEAACOConfig = field(default_factory=LAEAACOConfig)
    evaluation: EvaluationConfig = field(default_factory=EvaluationConfig)


def _tuple(values: Any) -> tuple:
    return tuple(values) if values is not None else tuple()


def load_config(path: str | Path) -> StudyConfig:
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    exp = raw.get("experiment", {})
    top = raw.get("topology", {})
    traffic = TrafficConfig(**raw.get("traffic", {}))
    la_raw = dict(raw.get("la_eaaco", {}))
    for key in ("guidance_weights", "compromise_weights"):
        if key in la_raw:
            la_raw[key] = tuple(float(x) for x in la_raw[key])
    la_cfg = LAEAACOConfig(**la_raw)
    ev_cfg = EvaluationConfig(**raw.get("evaluation", {}))
    return StudyConfig(
        topologies=_tuple(exp.get("topologies", ("case118", "case300"))),
        controller_counts=tuple(int(x) for x in exp.get("controller_counts", range(2, 10))),
        blind_seeds=tuple(int(x) for x in exp.get("blind_seeds", range(30, 40))),
        evaluations=int(exp.get("evaluations", 500)),
        algorithms=_tuple(exp.get("algorithms", StudyConfig().algorithms)),
        latency_targets_ms={k: float(v) for k, v in top.get("latency_targets_ms", {}).items()},
        traffic=traffic,
        la_eaaco=la_cfg,
        evaluation=ev_cfg,
    )

