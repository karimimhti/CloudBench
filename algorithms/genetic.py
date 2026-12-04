# algorithms/genetic.py


import numpy as np

from core.models import Task, VirtualMachine
from core.scheduler import evaluate_schedule


def genetic_schedule(
    tasks: list[Task],
    vms: list[VirtualMachine],
    seed: int | None = None,
    population_size: int = 50,
    generations: int = 100,
    crossover_rate: float = 0.8,
    mutation_rate: float = 0.05,
    elite_size: int = 2,
    tournament_size: int = 3,
) -> dict:

    if not tasks:
        raise ValueError("At least one task is required.")

    if not vms:
        raise ValueError("At least one VM is required.")

    if population_size < 2:
        raise ValueError("Population size must be at least 2.")

    if generations < 1:
        raise ValueError("Generations must be positive.")

    if not 0 <= mutation_rate <= 1:
        raise ValueError("Invalid mutation rate.")

    if not 0 <= crossover_rate <= 1:
        raise ValueError("Invalid crossover rate.")

    if not 1 <= elite_size < population_size:
        raise ValueError("Invalid elite size.")

    if not 1 <= tournament_size <= population_size:
        raise ValueError("Invalid tournament size.")

    rng = np.random.default_rng(seed)

    task_count = len(tasks)
    vm_count = len(vms)

    def fitness(chromosome):
        result = evaluate_schedule(tasks, vms, chromosome.tolist())
        return result["makespan"]

    # Initialize population
    population = rng.integers(0, vm_count, size=(population_size, task_count))

    best_history = []

    for generation in range(generations):

        # Evaluate population
        scores = np.array([fitness(chromosome) for chromosome in population])

        # Sort by ascending Makespan
        sorted_indices = np.argsort(scores)

        population = population[sorted_indices]
        scores = scores[sorted_indices]

        best_history.append(float(scores[0]))

        # Elitism
        new_population = [chromosome.copy() for chromosome in population[:elite_size]]

        # Tournament Selection
        def select_parent():
            candidates = rng.choice(
                population_size, size=tournament_size, replace=False
            )

            winner = candidates[np.argmin(scores[candidates])]

            return population[winner].copy()

        # Generate offspring
        while len(new_population) < population_size:

            parent1 = select_parent()
            parent2 = select_parent()

            child1 = parent1.copy()
            child2 = parent2.copy()

            # Single-point crossover
            if task_count > 1 and rng.random() < crossover_rate:

                point = rng.integers(1, task_count)

                child1 = np.concatenate([parent1[:point], parent2[point:]])

                child2 = np.concatenate([parent2[:point], parent1[point:]])

            # Mutation
            for child in (child1, child2):

                mutation_mask = rng.random(task_count) < mutation_rate

                mutation_count = int(mutation_mask.sum())

                if mutation_count > 0:
                    child[mutation_mask] = rng.integers(
                        0, vm_count, size=mutation_count
                    )

                new_population.append(child)

                if len(new_population) >= population_size:
                    break

        population = np.array(new_population)

    # Final evaluation
    final_scores = np.array([fitness(chromosome) for chromosome in population])

    best_index = int(np.argmin(final_scores))

    best_chromosome = population[best_index].tolist()

    result = evaluate_schedule(tasks, vms, best_chromosome)

    result["best_history"] = best_history
    result["generations"] = generations

    return result
