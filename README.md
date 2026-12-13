# CloudBench

CloudBench is a Python-based university project developed as part of the Cloud Computing course. It simulates independent tasks running on heterogeneous virtual machines with different processing capacities (MIPS) to implement, evaluate, and compare task scheduling algorithms based on Makespan and execution time.

## Features

- Task and Virtual Machine generation
- Heterogeneous VM simulation
- Implementation of four scheduling algorithms
- Makespan calculation
- Execution time measurement
- Statistical analysis of experiment results
- Algorithm ranking and performance comparison
- Excel report generation
- Interactive charts using Plotly
- Web-based dashboard using Streamlit

## System Architecture

```mermaid
flowchart LR
    A["Experiment Setup"] --> B["Data Generation"]

    subgraph S["Scheduling Algorithms"]
        direction TB
        C["Random"]
        D["Greedy"]
        E["Genetic"]
        F["Softmax-based ALB"]
    end

    B --> C
    B --> D
    B --> E
    B --> F

    C --> G["Schedule Evaluation"]
    D --> G
    E --> G
    F --> G

    G --> H["Performance Analysis"]
    H --> I["Reports & Dashboard"]
```

## Scheduling Algorithms

CloudBench currently implements four scheduling algorithms:

| Algorithm | Description                                        |
| --------- | -------------------------------------------------- |
| Random    | Assigns tasks randomly to virtual machines.        |
| Greedy    | Uses a greedy scheduling strategy to assign tasks. |
| Genetic   | Uses a Genetic Algorithm to find task assignments. |
| LLM       | Uses an Adaptive Load Balancing (ALB) approach.    |

## Experimental Scenarios

Two scenarios are used to evaluate the algorithms.

### Scenario 1: Varying Number of Tasks

The number of virtual machines remains fixed at 25 while the number of tasks changes.

| Number of Tasks | Number of VMs |
| --------------: | ------------: |
|              50 |            25 |
|             100 |            25 |
|             150 |            25 |
|             200 |            25 |
|             250 |            25 |

### Scenario 2: Varying Number of Virtual Machines

The number of tasks remains fixed at 200 while the number of virtual machines changes.

| Number of Tasks | Number of VMs |
| --------------: | ------------: |
|             200 |            10 |
|             200 |            20 |
|             200 |            30 |
|             200 |            40 |
|             200 |            50 |

Each configuration is evaluated over 20 repetitions.

This results in:

- 10 experiment configurations
- 20 repetitions per configuration
- 4 algorithms

**Total: 800 algorithm executions.**

## Performance Metrics

The following metrics are used for evaluation:

- **Makespan:** The maximum completion time among all virtual machines.
- **Mean Makespan:** Average Makespan across repetitions.
- **Minimum Makespan:** Best Makespan obtained.
- **Maximum Makespan:** Worst Makespan obtained.
- **Standard Deviation:** Measures the variation in results.
- **Runtime:** Time required by each scheduling algorithm.
- **Improvement:** Percentage difference in Makespan relative to the Greedy algorithm.

## Requirements

- Python 3.10+
- NumPy
- Pandas
- Plotly
- Streamlit
- OpenPyXL

## Installation

Clone the repository:

```bash
git clone https://github.com/karimimhti/CloudBench.git
cd CloudBench
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment.

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running Experiments

To run the experiment runner:

```bash
python -m experiments.runner
```

The number of repetitions and experiment configurations can be adjusted in the experiment settings.

## Running the Dashboard

Start the Streamlit application:

```bash
streamlit run app.py
```

The dashboard provides:

- Experiment configuration
- Algorithm performance comparison
- Statistical summaries
- Algorithm rankings
- Raw experiment results
- Excel report export
- Interactive performance charts

## License

This project is developed for academic and educational purposes.
