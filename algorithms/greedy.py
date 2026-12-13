# algorithms/greedy.py


from core.models import Task, VirtualMachine
from core.scheduler import evaluate_schedule


def greedy_schedule(tasks: list[Task], vms: list[VirtualMachine]) -> dict:

    if not vms:
        raise ValueError("At least one VM is required.")

    # Sort tasks by MI in descending order
    sorted_tasks = sorted(enumerate(tasks), key=lambda item: item[1].mi, reverse=True)

    # Example:
    # T1: 1000
    # T2: 3500
    # T3: 1200
    # Sordted Tasks: [T2, T3, T1]

    vm_loads = [0.0] * len(vms)  # VM load in MIPS, initially 0

    # Stores each task index and assigned VM index
    assignments = [0] * len(tasks)

    # Example:
    # 3 VMs, 3 Taks -> [2,  0,  1]
    #                  [T0, T1, T2]

    for original_index, task in sorted_tasks:

        best_vm = min(
            range(len(vms)),
            key=lambda vm_index: (
                vm_loads[vm_index] + task.mi / vms[vm_index].mips,
                vm_index,  # if two VM have the same load, the one with the lower index is chosen
            ),
        )

        # Example:
        # 3 VMs: [2000, 4000, 8000] MIPS, vm_loads=0
        # T0: 1000 MI
        # Result:
        #   VM0: 0 + (1000/2000) = 0.5
        #   VM1: 0 + (1000/4000) = 0.25
        #   VM2: 0 + (1000/8000) = 0.125
        #   Best VM: VM2

        assignments[original_index] = best_vm

        vm_loads[best_vm] += task.mi / vms[best_vm].mips  # Update VM load

    return evaluate_schedule(tasks, vms, assignments)
