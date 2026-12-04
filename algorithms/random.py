# algorithms/random.py


import numpy as np

from core.models import Task, VirtualMachine
from core.scheduler import evaluate_schedule


def random_schedule(
    tasks: list[Task], vms: list[VirtualMachine], seed: int | None = None
) -> dict:

    if not vms:
        raise ValueError("At least one VM is required.")

    rng = np.random.default_rng(seed)

    assignments = rng.integers(low=0, high=len(vms), size=len(tasks)).tolist()

    return evaluate_schedule(tasks, vms, assignments)
