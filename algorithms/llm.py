# algorithms/llm.py


import math
import random

from core.scheduler import evaluate_schedule


def llm_schedule(
    tasks,
    vms,
    seed=None,
    restarts=20,
    alpha=0.7,
    temperature=0.15,
):
    if not tasks or not vms:
        raise ValueError("Tasks and VMs must not be empty.")

    if restarts < 1:
        raise ValueError("Restarts must be at least 1.")

    if not 0 <= alpha <= 1:
        raise ValueError("Alpha must be between 0 and 1.")

    if temperature <= 0:
        raise ValueError("Temperature must be positive.")

    rng = random.Random(seed)

    task_count = len(tasks)
    vm_count = len(vms)

    # Calculate execition time for each Task on each VM
    durations = [[task.mi / vm.mips for vm in vms] for task in tasks]

    best_assignments = None
    best_makespan = float("inf")
    best_history = []

    for _ in range(restarts):

        assignments = [-1] * task_count  # -1 means unassigned
        vm_loads = [0.0] * vm_count

        # Example:
        # assignments: [-1, -1, -1]
        # vm_loads: [0.0, 0.0]

        # Generate an index of tasks and sort randomly
        task_order = list(range(task_count))
        rng.shuffle(task_order)

        # Sort by MI (decreasing)
        task_order.sort(
            key=lambda i: tasks[i].mi,
            reverse=True,
        )

        for task_index in task_order:

            scores = []

            for vm_index in range(vm_count):

                execution_time = durations[task_index][vm_index]

                score = alpha * vm_loads[vm_index] + (1 - alpha) * execution_time

                scores.append(score)

            # Convert scores into probabilities using softmax
            min_score = min(scores)

            weights = [math.exp(-(score - min_score) / temperature) for score in scores]

            total_weight = sum(weights)

            probabilities = [weight / total_weight for weight in weights]

            selected_vm = rng.choices(
                range(vm_count),
                weights=probabilities,
                k=1,
            )[0]

            assignments[task_index] = selected_vm  # Store Task assignment to VM

            vm_loads[selected_vm] += durations[task_index][
                selected_vm
            ]  # Update VM load

        result = evaluate_schedule(
            tasks,
            vms,
            assignments,
        )

        if result["makespan"] < best_makespan:
            best_makespan = result["makespan"]
            best_assignments = assignments.copy()

        best_history.append(best_makespan)

    final_result = evaluate_schedule(
        tasks,
        vms,
        best_assignments,
    )

    final_result["best_history"] = best_history
    final_result["restarts"] = restarts

    return final_result
