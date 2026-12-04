# core/data_generator.py


import numpy as np

from core.models import Task, VirtualMachine

TASK_MI_MIN = 1_000
TASK_MI_MAX = 100_000

VM_MIPS_MIN = 2_000
VM_MIPS_MAX = 16_000


def generate_tasks(count: int, rng: np.random.Generator) -> list[Task]:

    if count <= 0:
        raise ValueError("Task count must be positive.")

    values = rng.integers(TASK_MI_MIN, TASK_MI_MAX, size=count)

    return [Task(id=i, mi=int(values[i])) for i in range(count)]


def generate_vms(count: int, rng: np.random.Generator) -> list[VirtualMachine]:

    if count <= 0:
        raise ValueError("VM count must be positive.")

    values = rng.integers(VM_MIPS_MIN, VM_MIPS_MAX, size=count)

    return [VirtualMachine(id=i, mips=int(values[i])) for i in range(count)]


def generate_problem(
    task_count: int, vm_count: int, seed: int | None = None
) -> tuple[list[Task], list[VirtualMachine]]:

    rng = np.random.default_rng(seed)

    tasks = generate_tasks(task_count, rng)
    vms = generate_vms(vm_count, rng)

    return tasks, vms
