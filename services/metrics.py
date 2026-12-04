# services/metrics.py


import pandas as pd


def calculate_summary(results: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate statistical metrics for each scenario,
    configuration, and algorithm.
    """

    required_columns = {
        "scenario",
        "task_count",
        "vm_count",
        "algorithm",
        "makespan",
        "runtime_seconds",
    }

    missing_columns = required_columns - set(results.columns)

    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    if results.empty:
        raise ValueError("Results DataFrame must not be empty.")

    summary = results.groupby(
        [
            "scenario",
            "task_count",
            "vm_count",
            "algorithm",
        ],
        as_index=False,
    ).agg(
        makespan_mean=("makespan", "mean"),
        makespan_min=("makespan", "min"),
        makespan_max=("makespan", "max"),
        makespan_std=("makespan", "std"),
        runtime_mean=("runtime_seconds", "mean"),
        runtime_min=("runtime_seconds", "min"),
        runtime_max=("runtime_seconds", "max"),
        runtime_std=("runtime_seconds", "std"),
        repetitions=("makespan", "count"),
    )

    # Standard deviation is zero when only one observation exists.
    summary = summary.fillna(
        {
            "makespan_std": 0.0,
            "runtime_std": 0.0,
        }
    )

    return summary


def calculate_algorithm_ranking(
    summary: pd.DataFrame,
) -> pd.DataFrame:
    """
    Rank algorithms by average Makespan for each configuration.
    Lower Makespan receives a better rank.
    """

    required_columns = {
        "scenario",
        "task_count",
        "vm_count",
        "algorithm",
        "makespan_mean",
    }

    missing_columns = required_columns - set(summary.columns)

    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    ranking = summary.copy()

    ranking["rank"] = (
        ranking.groupby(["scenario", "task_count", "vm_count"])["makespan_mean"]
        .rank(method="min", ascending=True)
        .astype(int)
    )

    return ranking.sort_values(
        ["scenario", "task_count", "vm_count", "rank"]
    ).reset_index(drop=True)


def calculate_improvement(
    summary: pd.DataFrame,
    baseline_algorithm: str = "Greedy",
) -> pd.DataFrame:
    """
    Calculate percentage improvement relative to a baseline.

    Positive value: better than baseline.
    Negative value: worse than baseline.
    """

    required_columns = {
        "scenario",
        "task_count",
        "vm_count",
        "algorithm",
        "makespan_mean",
    }

    missing_columns = required_columns - set(summary.columns)

    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    result = summary.copy()

    baseline = result[result["algorithm"] == baseline_algorithm][
        [
            "scenario",
            "task_count",
            "vm_count",
            "makespan_mean",
        ]
    ].rename(columns={"makespan_mean": "baseline_makespan"})

    result = result.merge(
        baseline,
        on=["scenario", "task_count", "vm_count"],
        how="left",
    )

    result["improvement_percent"] = (
        (result["baseline_makespan"] - result["makespan_mean"])
        / result["baseline_makespan"]
    ) * 100

    return result
