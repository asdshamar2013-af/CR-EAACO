from __future__ import annotations

import numpy as np

from .models import Evaluation


def dominates(left: np.ndarray, right: np.ndarray, atol: float = 1e-12) -> bool:
    return bool(np.all(left <= right + atol) and np.any(left < right - atol))


class ParetoArchive:
    def __init__(self) -> None:
        self._items: list[Evaluation] = []

    def __len__(self) -> int:
        return len(self._items)

    def __iter__(self):
        return iter(self._items)

    @property
    def items(self) -> list[Evaluation]:
        return list(self._items)

    def add(self, candidate: Evaluation) -> bool:
        if any(dominates(item.objectives, candidate.objectives) for item in self._items):
            return False
        kept: list[Evaluation] = []
        for item in self._items:
            same_placement = np.array_equal(item.placement, candidate.placement)
            same_objectives = np.allclose(item.objectives, candidate.objectives, atol=1e-12, rtol=0)
            if dominates(candidate.objectives, item.objectives):
                continue
            if same_placement or same_objectives:
                if candidate.guidance_score < item.guidance_score:
                    continue
                return False
            kept.append(item)
        kept.append(candidate)
        self._items = kept
        return True

    def best_guidance(self) -> Evaluation:
        if not self._items:
            raise ValueError("Pareto archive is empty")
        return min(self._items, key=lambda item: (item.guidance_score, tuple(item.placement)))

    def select_compromise(self, weights: np.ndarray, epsilon: float = 1e-12) -> Evaluation:
        if not self._items:
            raise ValueError("Pareto archive is empty")
        matrix = np.stack([item.objectives for item in self._items])
        low, high = matrix.min(axis=0), matrix.max(axis=0)
        normalized = (matrix - low) / (high - low + epsilon)
        scores = normalized @ weights
        index = min(range(len(self._items)), key=lambda i: (float(scores[i]), tuple(self._items[i].placement)))
        return self._items[index]


def nondominated_mask(objectives: np.ndarray) -> np.ndarray:
    keep = np.ones(len(objectives), dtype=bool)
    for i in range(len(objectives)):
        if any(dominates(objectives[j], objectives[i]) for j in range(len(objectives)) if j != i):
            keep[i] = False
    return keep

