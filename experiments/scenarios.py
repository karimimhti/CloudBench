# experiments/scenarios.py

SCENARIOS = {
    "Scenario 1": [
        {"task_count": 50, "vm_count": 25},
        {"task_count": 100, "vm_count": 25},
        {"task_count": 150, "vm_count": 25},
        {"task_count": 200, "vm_count": 25},
        {"task_count": 250, "vm_count": 25},
    ],
    "Scenario 2": [
        {"task_count": 200, "vm_count": 10},
        {"task_count": 200, "vm_count": 20},
        {"task_count": 200, "vm_count": 30},
        {"task_count": 200, "vm_count": 40},
        {"task_count": 200, "vm_count": 50},
    ],
}

REPETITIONS = 20

ALGORITHM_NAMES = [
    "Random",
    "Greedy",
    "Genetic",
    "LLM",
]
