# algorithms/random.py


import numpy as np

from core.models import Task, VirtualMachine
from core.scheduler import evaluate_schedule


def random_schedule(
    tasks: list[Task], vms: list[VirtualMachine], seed: int | None = None
) -> dict:

    if not vms:
        raise ValueError("At least one VM is required.")

    rng = np.random.default_rng(
        seed
    )  # random number generator, used for reproducibility

    assignments = rng.integers(low=0, high=len(vms), size=len(tasks)).tolist()

    # Example:
    # 3 VMs, 5 Taks -> [1,  0,  2,  1,  0]
    #                  [T0, T1, T2, T3, T4]

    return evaluate_schedule(tasks, vms, assignments)
