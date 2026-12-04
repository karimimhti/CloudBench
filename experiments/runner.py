# experiments/runner.py


import random
import time

import numpy as np
import pandas as pd

from algorithms.genetic import genetic_schedule
from algorithms.greedy import greedy_schedule
from algorithms.llm import llm_schedule
from algorithms.random import random_schedule
from core.data_generator import generate_problem
from experiments.scenarios import ALGORITHM_NAMES, REPETITIONS, SCENARIOS


def run_algorithm(algorithm_name, tasks, vms, seed):

    if algorithm_name == "Random":
        return random_schedule(tasks, vms, seed=seed)

    if algorithm_name == "Greedy":
        return greedy_schedule(tasks, vms)

    if algorithm_name == "Genetic":
        return genetic_schedule(
            tasks,
            vms,
            seed=seed,
            population_size=50,
            generations=100,
        )

    if algorithm_name == "LLM":
        return llm_schedule(
            tasks,
            vms,
            seed=seed,
            restarts=20,
        )

    raise ValueError(f"Unknown algorithm: {algorithm_name}")


def run_experiments(repetitions=REPETITIONS, base_seed=42):

    if repetitions <= 0:
        raise ValueError("Repetitions must be positive.")

    records = []

    total_configurations = sum(
        len(configurations) for configurations in SCENARIOS.values()
    )

    total_runs = total_configurations * repetitions * len(ALGORITHM_NAMES)

    completed_runs = 0

    print("=" * 65)
    print("CLOUDBENCH EXPERIMENT RUNNER")
    print("=" * 65)

    print("Total configurations:", total_configurations)
    print("Repetitions:", repetitions)
    print("Algorithms:", len(ALGORITHM_NAMES))
    print("Algorithm names:", ", ".join(ALGORITHM_NAMES))
    print("Total executions:", total_runs)

    for scenario_index, (scenario_name, configurations) in enumerate(SCENARIOS.items()):

        print(f"\n{'=' * 65}")
        print(scenario_name)
        print(f"{'=' * 65}")

        for config_index, config in enumerate(configurations):

            task_count = config["task_count"]
            vm_count = config["vm_count"]

            print(f"\nConfiguration: Tasks={task_count}, VMs={vm_count}")

            for repetition in range(repetitions):

                # Generate one shared dataset for all algorithms.
                dataset_seed = (
                    base_seed
                    + scenario_index * 1_000_000
                    + config_index * 100_000
                    + repetition
                )

                tasks, vms = generate_problem(
                    task_count=task_count,
                    vm_count=vm_count,
                    seed=dataset_seed,
                )

                for algorithm_index, algorithm_name in enumerate(ALGORITHM_NAMES):

                    # Independent and reproducible algorithm seed.
                    algorithm_seed = (
                        base_seed
                        + scenario_index * 1_000_000
                        + config_index * 100_000
                        + repetition * 10
                        + algorithm_index
                    )

                    # Isolate global random states.
                    python_state = random.getstate()
                    numpy_state = np.random.get_state()

                    try:
                        start_time = time.perf_counter()

                        result = run_algorithm(
                            algorithm_name,
                            tasks,
                            vms,
                            algorithm_seed,
                        )

                        runtime = time.perf_counter() - start_time

                    finally:
                        random.setstate(python_state)
                        np.random.set_state(numpy_state)

                    record = {
                        "scenario": scenario_name,
                        "task_count": task_count,
                        "vm_count": vm_count,
                        "repetition": repetition + 1,
                        "dataset_seed": dataset_seed,
                        "algorithm_seed": algorithm_seed,
                        "algorithm": algorithm_name,
                        "makespan": result["makespan"],
                        "runtime_seconds": runtime,
                    }

                    records.append(record)

                    completed_runs += 1

                    print(
                        f"[{completed_runs}/{total_runs}] "
                        f"{algorithm_name:<8} | "
                        f"Makespan: {result['makespan']:.6f} | "
                        f"Time: {runtime:.4f}s"
                    )

    return pd.DataFrame(records)


if __name__ == "__main__":

    # Pilot run: 2 repetitions per configuration.
    results = run_experiments(repetitions=2)

    print("\n" + "=" * 65)
    print("EXPERIMENTS COMPLETED")
    print("=" * 65)

    print("Total records:", len(results))

    print("\nFirst 10 records:")
    print(results.head(10).to_string(index=False))

    print("\nRecords per algorithm:")
    print(results["algorithm"].value_counts())

    print("\nRecords per scenario:")
    print(results["scenario"].value_counts())
