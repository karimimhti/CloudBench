# algorithms/greedy.py


from core.models import Task, VirtualMachine
from core.scheduler import evaluate_schedule


def greedy_schedule(tasks: list[Task], vms: list[VirtualMachine]) -> dict:

    if not vms:
        raise ValueError("At least one VM is required.")

    # Sort tasks by MI in descending order
    sorted_tasks = sorted(enumerate(tasks), key=lambda item: item[1].mi, reverse=True)

    vm_loads = [0.0] * len(vms)

    # Original task index -> VM index
    assignments = [0] * len(tasks)

    for original_index, task in sorted_tasks:

        best_vm = min(
            range(len(vms)),
            key=lambda vm_index: (
                vm_loads[vm_index] + task.mi / vms[vm_index].mips,
                vm_index,
            ),
        )

        assignments[original_index] = best_vm

        vm_loads[best_vm] += task.mi / vms[best_vm].mips

    return evaluate_schedule(tasks, vms, assignments)
