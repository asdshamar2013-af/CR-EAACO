import numpy as np

from la_eaaco.archive import ParetoArchive
from la_eaaco.models import Evaluation


def item(value, placement):
    objectives = np.asarray(value, dtype=float)
    return Evaluation(
        placement=np.asarray(placement),
        assignment=np.zeros(2, dtype=int),
        objectives=objectives,
        mean_latency=objectives[0],
        p95_latency=objectives[0],
        load_imbalance=objectives[1],
        backup_latency=objectives[2],
        guidance_score=float(objectives.sum()),
    )


def test_archive_removes_dominated_items():
    archive = ParetoArchive()
    archive.add(item((2, 2, 2), (0, 1)))
    archive.add(item((1, 1, 1), (1, 2)))
    assert len(archive) == 1
    assert np.allclose(archive.items[0].objectives, (1, 1, 1))


def test_compromise_selection():
    archive = ParetoArchive()
    archive.add(item((1, 4, 4), (0, 1)))
    archive.add(item((2, 2, 2), (1, 2)))
    archive.add(item((4, 1, 1), (2, 3)))
    selected = archive.select_compromise(np.array((3.0, 1.0, 0.5)))
    assert tuple(selected.placement) == (0, 1)

