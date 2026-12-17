from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class Evaluation:
    placement: np.ndarray
    assignment: np.ndarray
    objectives: np.ndarray
    mean_latency: float
    p95_latency: float
    load_imbalance: float
    backup_latency: float
    guidance_score: float


@dataclass
class OptimizationResult:
    algorithm: str
    placement: np.ndarray
    selected_bus_ids: np.ndarray
    evaluation: Evaluation
    archive: list[Evaluation]
    evaluations: int
    convergence_evaluation: int
    runtime_seconds: float

