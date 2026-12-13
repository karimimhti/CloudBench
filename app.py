# app.py


import pandas as pd
import streamlit as st

from experiments.runner import run_experiments
from experiments.scenarios import REPETITIONS
from services.excel_export import export_excel_report
from services.metrics import (
    calculate_algorithm_ranking,
    calculate_improvement,
    calculate_summary,
)
from services.visualization import create_comparison_dashboard, export_dashboard

st.set_page_config(
    page_title="CloudBench",
    layout="wide",
)


st.title("CloudBench")
st.caption("Cloud Computing Task Scheduling Benchmark")


# Sidebar

st.sidebar.header("Experiment Configuration")

repetitions = st.sidebar.number_input(
    "Number of Repetitions",
    min_value=1,
    max_value=100,
    value=REPETITIONS,
    step=1,
)

base_seed = st.sidebar.number_input(
    "Base Random Seed",
    min_value=0,
    value=42,
    step=1,
)

st.sidebar.divider()

st.sidebar.write("Algorithms")

for algorithm in ["Random", "Greedy", "Genetic", "LLM"]:
    st.sidebar.checkbox(
        algorithm,
        value=True,
        disabled=True,
    )

st.sidebar.caption("All four algorithms are included in each experiment.")


# Run Experiments

if st.sidebar.button(
    "Run Experiments",
    type="primary",
    use_container_width=True,
):

    with st.spinner("Running experiments..."):

        results = run_experiments(
            repetitions=int(repetitions),
            base_seed=int(base_seed),
        )

        summary = calculate_summary(results)

        ranking = calculate_algorithm_ranking(summary)

        improvement = calculate_improvement(
            summary,
            baseline_algorithm="Greedy",
        )

        dashboard = create_comparison_dashboard(summary)

        excel_path = export_excel_report(
            results=results,
            summary=summary,
            ranking=ranking,
            improvement=improvement,
        )

        html_path = export_dashboard(dashboard)

        st.session_state["results"] = results
        st.session_state["summary"] = summary
        st.session_state["ranking"] = ranking
        st.session_state["improvement"] = improvement
        st.session_state["dashboard"] = dashboard
        st.session_state["excel_path"] = excel_path
        st.session_state["html_path"] = html_path

    st.success("Experiments completed successfully!")


# Results

if "results" not in st.session_state:

    st.info("Configure the experiment and click " "'Run Experiments' to get started.")

else:

    results = st.session_state["results"]
    summary = st.session_state["summary"]
    ranking = st.session_state["ranking"]
    improvement = st.session_state["improvement"]
    dashboard = st.session_state["dashboard"]

    st.divider()

    # Summary Cards
    st.subheader("Experiment Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Executions",
        len(results),
    )

    col2.metric(
        "Configurations",
        results[["scenario", "task_count", "vm_count"]].drop_duplicates().shape[0],
    )

    col3.metric(
        "Algorithms",
        results["algorithm"].nunique(),
    )

    col4.metric(
        "Repetitions",
        int(repetitions),
    )

    st.divider()

    # Dashboard
    st.subheader("Performance Comparison")

    st.plotly_chart(
        dashboard,
        use_container_width=True,
    )

    st.divider()

    # Statistical Summary
    st.subheader("Statistical Summary")

    st.dataframe(
        summary.round(6),
        use_container_width=True,
        hide_index=True,
    )

    st.divider()

    # Ranking
    st.subheader("Algorithm Ranking")

    st.dataframe(
        ranking[
            [
                "scenario",
                "task_count",
                "vm_count",
                "algorithm",
                "makespan_mean",
                "rank",
            ]
        ].round(6),
        use_container_width=True,
        hide_index=True,
    )

    st.divider()

    # Improvement
    # st.subheader("Improvement over Greedy")

    # st.dataframe(
    #     improvement[
    #         [
    #             "scenario",
    #             "task_count",
    #             "vm_count",
    #             "algorithm",
    #             "improvement_percent",
    #         ]
    #     ].round(4),
    #     use_container_width=True,
    #     hide_index=True,
    # )

    # st.divider()

    # Raw Results
    # with st.expander("View Raw Experiment Results"):

    #     st.dataframe(
    #         results,
    #         use_container_width=True,
    #         hide_index=True,
    #     )

    # Downloads
    st.divider()

    st.subheader("Download Reports")

    col1, col2 = st.columns(2)

    with open(
        st.session_state["excel_path"],
        "rb",
    ) as file:
        col1.download_button(
            label="Download Excel Report",
            data=file,
            file_name="cloudbench_results.xlsx",
            mime=(
                "application/vnd.openxmlformats-officedocument." "spreadsheetml.sheet"
            ),
            use_container_width=True,
        )

    with open(
        st.session_state["html_path"],
        "rb",
    ) as file:
        col2.download_button(
            label="Download HTML Dashboard",
            data=file,
            file_name="cloudbench_dashboard.html",
            mime="text/html",
            use_container_width=True,
        )
