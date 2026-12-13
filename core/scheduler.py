# core/scheduler.py


from core.models import Task, VirtualMachine


def calculate_execution_time(task: Task, vm: VirtualMachine) -> float:
    """
    Calculate execution time of a task on a VM.
    """
    return task.mi / vm.mips


def evaluate_schedule(
    tasks: list[Task], vms: list[VirtualMachine], assignments: list[int]
) -> dict:
    """
    Evaluate a complete task-to-VM assignment.
    """

    if not vms:
        raise ValueError("At least one VM is required.")

    if len(tasks) != len(assignments):
        raise ValueError("Each task must have exactly one VM assignment.")

    vm_completion_times = [0.0] * len(vms)
    vm_task_counts = [0] * len(vms)

    task_execution_times = []

    for task, vm_index in zip(tasks, assignments):

        if not isinstance(vm_index, int):
            raise TypeError("VM index must be an integer.")

        if not 0 <= vm_index < len(vms):
            raise ValueError("Invalid VM index.")

        vm = vms[vm_index]

        # Calculate execution time of the task on the VM
        execution_time = calculate_execution_time(task, vm)

        # Sums up the execution time for each VM
        vm_completion_times[vm_index] += execution_time
        vm_task_counts[vm_index] += 1

        task_execution_times.append(execution_time)

    # Calculate makespan
    makespan = max(vm_completion_times, default=0.0)

    return {
        "makespan": makespan,
        "vm_completion_times": vm_completion_times,
        "vm_task_counts": vm_task_counts,
        "task_execution_times": task_execution_times,
        "assignments": assignments.copy(),
    }
