from __future__ import annotations

import numpy as np

from .config import TrafficConfig
from .topology import Topology


def generate_traffic(topology: Topology, seed: int, config: TrafficConfig) -> np.ndarray:
    """Generate the frozen 24-interval synthetic smart-grid demand matrix."""
    rng = np.random.default_rng(seed)
    phase = topology.service_phases + rng.normal(0.0, config.phase_noise_sd, len(topology.bus_ids))
    time = np.arange(config.intervals, dtype=float)[:, None]
    profile = 1.0 + config.amplitude * np.sin(2.0 * np.pi * time / config.intervals + phase)
    return topology.base_demand[None, :] * profile

