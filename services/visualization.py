# services/visualization.py


from pathlib import Path

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

ALGORITHM_ORDER = [
    "Random",
    "Greedy",
    "Genetic",
    "LLM",
]


def create_comparison_dashboard(summary: pd.DataFrame):
    required_columns = {
        "scenario",
        "task_count",
        "vm_count",
        "algorithm",
        "makespan_mean",
        "runtime_mean",
    }

    missing = required_columns - set(summary.columns)

    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")

    fig = make_subplots(
        rows=2,
        cols=2,
        subplot_titles=[
            "Scenario 1 - Makespan",
            "Scenario 1 - Runtime",
            "Scenario 2 - Makespan",
            "Scenario 2 - Runtime",
        ],
        horizontal_spacing=0.12,
        vertical_spacing=0.16,
    )

    colors = px.colors.qualitative.Plotly

    for index, algorithm in enumerate(ALGORITHM_ORDER):
        color = colors[index % len(colors)]

        for scenario, row, x_column in [
            ("Scenario 1", 1, "task_count"),
            ("Scenario 2", 2, "vm_count"),
        ]:
            data = summary[
                (summary["scenario"] == scenario) & (summary["algorithm"] == algorithm)
            ].sort_values(x_column)

            if data.empty:
                continue

            x_label = "Number of Tasks" if scenario == "Scenario 1" else "Number of VMs"

            # Makespan
            fig.add_trace(
                go.Scatter(
                    x=data[x_column],
                    y=data["makespan_mean"],
                    name=algorithm,
                    legendgroup=algorithm,
                    showlegend=(row == 1),
                    mode="lines+markers",
                    line=dict(color=color, width=2.5),
                    marker=dict(size=7),
                    hovertemplate=(
                        f"{algorithm}<br>"
                        f"{x_label}: %{{x}}<br>"
                        "Makespan: %{y:.4f}"
                        "<extra></extra>"
                    ),
                ),
                row=row,
                col=1,
            )

            # Runtime
            fig.add_trace(
                go.Scatter(
                    x=data[x_column],
                    y=data["runtime_mean"],
                    name=algorithm,
                    legendgroup=algorithm,
                    showlegend=False,
                    mode="lines+markers",
                    line=dict(color=color, width=2.5),
                    marker=dict(size=7),
                    hovertemplate=(
                        f"{algorithm}<br>"
                        f"{x_label}: %{{x}}<br>"
                        "Runtime: %{y:.6f} seconds"
                        "<extra></extra>"
                    ),
                ),
                row=row,
                col=2,
            )

    fig.update_xaxes(title_text="Number of Tasks", row=1, col=1)
    fig.update_xaxes(title_text="Number of Tasks", row=1, col=2)

    fig.update_xaxes(title_text="Number of VMs", row=2, col=1)
    fig.update_xaxes(title_text="Number of VMs", row=2, col=2)

    fig.update_yaxes(title_text="Average Makespan", row=1, col=1)
    fig.update_yaxes(title_text="Runtime (seconds)", row=1, col=2)
    fig.update_yaxes(title_text="Average Makespan", row=2, col=1)
    fig.update_yaxes(title_text="Runtime (seconds)", row=2, col=2)

    # Runtime can vary considerably between algorithms.
    fig.update_yaxes(type="log", row=1, col=2)
    fig.update_yaxes(type="log", row=2, col=2)

    fig.update_layout(
        title={
            "text": "CloudBench",
            "x": 0.5,
            "xanchor": "center",
        },
        template="plotly_white",
        height=900,
        width=1400,
        hovermode="closest",
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.04,
            xanchor="center",
            x=0.5,
        ),
        margin=dict(t=130, b=70, l=80, r=50),
    )

    return fig


def export_dashboard(
    figure,
    output_path="results/cloudbench_dashboard.html",
):
    output_file = Path(output_path)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    figure.write_html(
        str(output_file),
        include_plotlyjs=True,
        full_html=True,
    )

    return str(output_file.resolve())
