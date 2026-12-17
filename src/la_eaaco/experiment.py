from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

from .algorithm import LAEAACO
from .baselines import make_algorithm
from .config import StudyConfig
from .objectives import hypervolume_monte_carlo, strict_n_minus_one_resilience
from .topology import load_matpower_topology
from .traffic import generate_traffic


FIELDS = [
    "topology", "algorithm", "K", "seed", "controllers", "mean_latency_ms",
    "p95_latency_ms", "load_imbalance", "backup_latency_ms", "n1_resilience",
    "archive_hypervolume", "runtime_s", "convergence_evaluation", "evaluations",
    "implementation_status",
]


# Canonical order fixes each algorithm's search-seed offset, so running a subset of
# algorithms reproduces exactly the runs of the full matrix.
CANONICAL_ORDER = [
    "Standard-ACO", "ACO-CP", "HACA", "IACO-LB", "PSO-CPP", "EAACO", "EAACO+", "EAACO++", "LA-EAACO",
]


def _algorithm(name: str, config: StudyConfig):
    return LAEAACO(config.la_eaaco) if name == "LA-EAACO" else make_algorithm(name, config.la_eaaco)


def run_study(
    config: StudyConfig,
    data_dir: str | Path,
    output_csv: str | Path,
    resume: bool = False,
) -> Path:
    data_dir = Path(data_dir)
    output_csv = Path(output_csv)
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    completed: set[tuple[str, str, int, int]] = set()
    if resume and output_csv.exists():
        with output_csv.open(newline="", encoding="utf-8") as handle:
            completed = {
                (row["topology"], row["algorithm"], int(row["K"]), int(row["seed"]))
                for row in csv.DictReader(handle)
            }
    mode = "a" if completed else "w"
    with output_csv.open(mode, newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        if not completed:
            writer.writeheader()
        for topology_index, topology_name in enumerate(config.topologies):
            topology = load_matpower_topology(
                data_dir / f"{topology_name}.m",
                topology_name,
                config.latency_targets_ms[topology_name],
            )
            for k in config.controller_counts:
                for seed in config.blind_seeds:
                    # Block seed depends only on K and the blind seed, so a topology
                    # gives identical traffic whether it is run alone or in the full matrix.
                    block_seed = 42 + 100 * k + seed
                    traffic = generate_traffic(topology, block_seed, config.traffic)
                    for algorithm_index, algorithm_name in enumerate(config.algorithms):
                        key = (topology_name, algorithm_name, k, seed)
                        if key in completed:
                            continue
                        search_seed = block_seed + 100_000 * (CANONICAL_ORDER.index(algorithm_name) + 1)
                        result = _algorithm(algorithm_name, config).optimize(
                            topology, k, traffic, search_seed, config.evaluations
                        )
                        archive_objectives = np.stack([item.objectives for item in result.archive])
                        hypervolume = hypervolume_monte_carlo(
                            archive_objectives,
                            topology,
                            topology.base_demand,
                            block_seed + 700_000,
                            config.evaluation,
                        )
                        resilience = strict_n_minus_one_resilience(
                            topology, result.placement, traffic, config.evaluation
                        )
                        ev = result.evaluation
                        writer.writerow(
                            {
                                "topology": topology_name,
                                "algorithm": algorithm_name,
                                "K": k,
                                "seed": seed,
                                "controllers": ";".join(map(str, result.selected_bus_ids)),
                                "mean_latency_ms": ev.mean_latency,
                                "p95_latency_ms": ev.p95_latency,
                                "load_imbalance": ev.load_imbalance,
                                "backup_latency_ms": ev.backup_latency,
                                "n1_resilience": resilience,
                                "archive_hypervolume": hypervolume,
                                "runtime_s": result.runtime_seconds,
                                "convergence_evaluation": result.convergence_evaluation,
                                "evaluations": result.evaluations,
                                "implementation_status": "paper_reference_implementation",
                            }
                        )
                        handle.flush()
                print(f"completed {topology_name} K={k}", flush=True)
    return output_csv

