"""Module for analytics and plotting."""

import textwrap
from pathlib import Path
from typing import Generator, List

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from pvd_fileparser.models import RunEvent


def iter_data(
    run_events: List[RunEvent],
) -> Generator[dict, None, None]:
    for idx, run_event in enumerate(run_events):
        for row in run_event.data:
            if row.time is not None and row.thickness is not None and row.time > 0:
                pm_params = getattr(run_event.header, row.process_module.lower())
                deposition_rate = row.thickness / row.time
                yield {
                    "run": idx + 1,
                    "date": run_event.header.date or "",
                    "data_log_filename": run_event.header.data_log_filename or "",
                    "initial_constant": getattr(pm_params, "initial_constant", None),
                    "linear_constant": getattr(pm_params, "linear_constant", None),
                    "parabolic_constant": getattr(
                        pm_params, "parabolic_constant", None
                    ),
                    "one_percent_usage": getattr(pm_params, "one_percent_usage", None),
                    "max_power": getattr(pm_params, "max_power", None),
                    "power_ratio": getattr(pm_params, "power_ratio", None),
                    "wafer_count": getattr(pm_params, "wafer_count", None),
                    "material": getattr(pm_params, "material", ""),
                    **row.dict(),
                    "deposition_rate": deposition_rate,
                }


#################################################
# SUMMARY STATS
#################################################
def save_summary_stats_by_run(run_events: List[RunEvent], output_dir: Path):
    df = pd.DataFrame(iter_data(run_events))
    if not df.empty:
        for process_module in df["process_module"].unique():
            pm_df = df[df["process_module"] == process_module]
            data_log_filename = pm_df["data_log_filename"].iloc[0]
            parameters = [
                "pressure_1",
                "pressure_2",
                "thickness",
                "temperature",
                "argon",
                "react_1",
                "react_2",
                "cathode_power",
                "cathode_1_voltage",
                "cathode_1_current",
                "cathode_2_voltage",
                "cathode_2_current",
                "anode_voltage",
                "anode_current",
                "substrate_forward_power",
                "substrate_reflected_power",
                "substrate_bias_voltage",
                "percent_remaining_1",
            ]
            for run in pm_df["run"].unique():
                run_df = pm_df[pm_df["run"] == run].sort_values("log_time")

                # Save summary statistics for each run
                summary_stats = run_df[parameters].describe().transpose()
                summary_filename = f"{Path(data_log_filename).stem}_{process_module}_run_{run}_summary_stats.csv"
                summary_stats.to_csv(output_dir / summary_filename)


#################################################
# PLOTS
#################################################
def plot_percent_remaining_vs_time(run_events: List[RunEvent], output_dir: Path):
    df = pd.DataFrame(iter_data(run_events))
    if not df.empty:
        for process_module in df["process_module"].unique():
            pm_df = df[df["process_module"] == process_module]
            data_log_filename = pm_df["data_log_filename"].iloc[0]
            max_date_dt = pd.to_datetime(pm_df["date"].max())
            min_date_dt = pd.to_datetime(pm_df["date"].min())
            title_str = f"""
                Data Log File: {data_log_filename}
                Date Range: {min_date_dt.strftime("%m/%d/%Y %H:%M:%S")} - {max_date_dt.strftime("%m/%d/%Y %H:%M:%S")}
                Process Module(s): {process_module}
                Material(s): {" | ".join(pm_df["material"].astype(str).unique())}
            """
            fig = plt.figure(figsize=(10, 8))
            fig.suptitle(textwrap.dedent(title_str))
            ax = sns.lineplot(
                data=pm_df,
                x="log_time",
                y="percent_remaining_1",
                errorbar=None,
            )
            ax.set_title("Target Percent Remaining Over Time")
            ax.set_xlabel("Date")
            ax.set_ylabel("Percent Remaining (%)")
            ax.tick_params(axis="x", labelrotation=45)
            fig.autofmt_xdate()
            fig.tight_layout()

            filename = f"{Path(data_log_filename).stem}_{process_module}_percent_remaining_vs_time.png"
            plt.savefig(output_dir / filename)
            plt.close()


def plot_thickness_vs_time(run_events: List[RunEvent], output_dir: Path):
    df = pd.DataFrame(iter_data(run_events))
    if not df.empty:
        for process_module in df["process_module"].unique():
            pm_df = df[df["process_module"] == process_module]
            data_log_filename = pm_df["data_log_filename"].iloc[0]
            max_date_dt = pd.to_datetime(pm_df["date"].max())
            min_date_dt = pd.to_datetime(pm_df["date"].min())
            title_str = f"""
                Data Log File: {data_log_filename}
                Date Range: {min_date_dt.strftime("%m/%d/%Y %H:%M:%S")} - {max_date_dt.strftime("%m/%d/%Y %H:%M:%S")}
                Process Module(s): {process_module}
                Material(s): {" | ".join(pm_df["material"].astype(str).unique())}
            """
            fig = plt.figure(figsize=(10, 8))
            fig.suptitle(textwrap.dedent(title_str))
            ax = sns.lineplot(
                data=pm_df,
                x="time",
                y="thickness",
                hue="run",
                palette="crest",
                errorbar=None,
            )
            ax.legend(
                title="Run",
                bbox_to_anchor=(1.05, 1),
                loc="upper left",
                borderaxespad=0,
            )
            ax.set_title("Thickness Over Time")
            ax.set_xlabel("Time (s)")
            ax.set_ylabel(r"Thickness ($\AA$)")
            fig.tight_layout()

            filename = (
                f"{Path(data_log_filename).stem}_{process_module}_thickness_vs_time.png"
            )
            plt.savefig(output_dir / filename)
            plt.close()


def plot_deposition_rate_vs_time(run_events: List[RunEvent], output_dir: Path):
    df = pd.DataFrame(iter_data(run_events))
    if not df.empty:
        for process_module in df["process_module"].unique():
            pm_df = df[df["process_module"] == process_module]
            data_log_filename = pm_df["data_log_filename"].iloc[0]
            max_date_dt = pd.to_datetime(pm_df["date"].max())
            min_date_dt = pd.to_datetime(pm_df["date"].min())
            title_str = f"""
                Data Log File: {data_log_filename}
                Date Range: {min_date_dt.strftime("%m/%d/%Y %H:%M:%S")} - {max_date_dt.strftime("%m/%d/%Y %H:%M:%S")}
                Process Module(s): {process_module}
                Material(s): {" | ".join(pm_df["material"].astype(str).unique())}
            """
            fig = plt.figure(figsize=(10, 8))
            fig.suptitle(textwrap.dedent(title_str))
            ax = sns.lineplot(
                data=pm_df,
                x="time",
                y="deposition_rate",
                hue="run",
                palette="crest",
                errorbar=None,
            )
            ax.legend(
                title="Run",
                bbox_to_anchor=(1.05, 1),
                loc="upper left",
                borderaxespad=0,
            )
            ax.set_title("Deposition Rate Over Time")
            ax.set_xlabel("Time (s)")
            ax.set_ylabel(r"Deposition Rate ($\AA$/s)")
            fig.tight_layout()

            filename = f"{Path(data_log_filename).stem}_{process_module}_deposition_rate_vs_time.png"
            plt.savefig(output_dir / filename)
            plt.close()


def plot_deposition_rate_by_run(run_events: List[RunEvent], output_dir: Path):
    df = pd.DataFrame(iter_data(run_events))
    if not df.empty:
        for process_module in df["process_module"].unique():
            pm_df = df[df["process_module"] == process_module]
            data_log_filename = pm_df["data_log_filename"].iloc[0]
            max_date_dt = pd.to_datetime(pm_df["date"].max())
            min_date_dt = pd.to_datetime(pm_df["date"].min())
            title_str = f"""
                Data Log File: {data_log_filename}
                Date Range: {min_date_dt.strftime("%m/%d/%Y %H:%M:%S")} - {max_date_dt.strftime("%m/%d/%Y %H:%M:%S")}
                Process Module(s): {process_module}
                Material(s): {" | ".join(pm_df["material"].astype(str).unique())}
            """
            fig = plt.figure(figsize=(10, 8))
            fig.suptitle(textwrap.dedent(title_str))
            ax = sns.boxplot(
                data=pm_df,
                x="run",
                y="deposition_rate",
                hue=pm_df["wafer_number"].astype(str),
                palette="crest",
            )
            ax.legend(
                title="Wafer Number",
                bbox_to_anchor=(1.05, 1),
                loc="upper left",
                borderaxespad=0,
            )
            ax.set_title("Deposition Rate by Run")
            ax.set_xlabel("Run")
            ax.set_ylabel(r"Deposition Rate ($\AA$/s)")
            fig.tight_layout()

            filename = f"{Path(data_log_filename).stem}_{process_module}_deposition_rate_by_run.png"
            plt.savefig(output_dir / filename)
            plt.close()


def plot_deposition_rate_vs_percent_remaining(
    run_events: List[RunEvent], output_dir: Path
):
    df = pd.DataFrame(iter_data(run_events))
    if not df.empty:
        for process_module in df["process_module"].unique():
            pm_df = df[df["process_module"] == process_module].copy()
            pm_df["percent_remaining_1"] = pd.to_numeric(
                pm_df["percent_remaining_1"], errors="coerce"
            )
            data_log_filename = pm_df["data_log_filename"].iloc[0]
            max_date_dt = pd.to_datetime(pm_df["date"].max())
            min_date_dt = pd.to_datetime(pm_df["date"].min())
            title_str = f"""
                Data Log File: {data_log_filename}
                Date Range: {min_date_dt.strftime("%m/%d/%Y %H:%M:%S")} - {max_date_dt.strftime("%m/%d/%Y %H:%M:%S")}
                Process Module(s): {process_module}
                Material(s): {" | ".join(pm_df["material"].astype(str).unique())}
            """

            fig = plt.figure(figsize=(10, 8))
            fig.suptitle(textwrap.dedent(title_str))
            ax = sns.scatterplot(
                data=pm_df,
                x="percent_remaining_1",
                y="deposition_rate",
                hue="run",
                palette="crest",
                alpha=0.7,
            )
            ax.legend(
                title="Run",
                bbox_to_anchor=(1.05, 1),
                loc="upper left",
                borderaxespad=0,
            )
            ax.set_title("Deposition Rate vs. Target Percent Remaining")
            ax.set_xlabel("Percent Remaining (%)")
            ax.set_ylabel(r"Deposition Rate ($\AA$/s)")
            ax.invert_xaxis()
            fig.tight_layout()

            filename = f"{Path(data_log_filename).stem}_{process_module}_deposition_rate_vs_percent_remaining.png"
            plt.savefig(output_dir / filename)
            plt.close()


def plot_parameters_vs_time(run_events: List[RunEvent], output_dir: Path):
    df = pd.DataFrame(iter_data(run_events))
    if not df.empty:
        for process_module in df["process_module"].unique():
            pm_df = df[df["process_module"] == process_module]
            data_log_filename = pm_df["data_log_filename"].iloc[0]
            parameters = [
                "pressure_1",
                "pressure_2",
                "thickness",
                "temperature",
                "argon",
                "react_1",
                "react_2",
                "cathode_power",
                "cathode_1_voltage",
                "cathode_1_current",
                "cathode_2_voltage",
                "cathode_2_current",
                "anode_voltage",
                "anode_current",
                "substrate_forward_power",
                "substrate_reflected_power",
                "substrate_bias_voltage",
                "percent_remaining_1",
            ]
            for run in pm_df["run"].unique():
                run_df = pm_df[pm_df["run"] == run].sort_values("log_time")
                n_params = len(parameters)
                n_cols = 3
                n_rows = (n_params + n_cols - 1) // n_cols
                fig, axes = plt.subplots(
                    n_rows, n_cols, figsize=(18, n_rows * 3), sharex=True
                )
                run_date_dt = pd.to_datetime(run_df["date"].max())
                title_str = f"""
                    Parameter Trends vs Time
                    Data Log File: {data_log_filename}
                    Date: {run_date_dt.strftime("%m/%d/%Y %H:%M:%S")}
                    Process Module(s): {process_module}
                    Material(s): {" | ".join(pm_df["material"].astype(str).unique())}
                    Run: {run}
                """
                fig.suptitle(textwrap.dedent(title_str), fontsize=16)

                for i, param in enumerate(parameters):
                    row, col = divmod(i, n_cols)
                    ax = axes[row, col]
                    sns.lineplot(
                        data=run_df,
                        x="time",
                        y=param,
                        ax=ax,
                        linewidth=1.5,
                        color="tab:blue",
                        errorbar=None,
                    )
                    ax.set_title(param.replace("_", " ").capitalize())
                    ax.grid()

                for i in range(n_params, n_rows * n_cols):
                    row, col = divmod(i, n_cols)
                    fig.delaxes(axes[row, col])

                # fig.tight_layout(rect=[0, 0.03, 1, 0.95])
                fig.tight_layout()

                subplot_filename = f"{Path(data_log_filename).stem}_{process_module}_run_{run}_params_vs_time.png"
                fig.savefig(output_dir / subplot_filename)
                plt.close()
