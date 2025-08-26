"""Command line interface for pvd_fileparser"""

from pathlib import Path
from typing import List

import rich_click as click
from rich.console import Console

from pvd_fileparser import (__version__, parse_dlg_file,
                            plot_deposition_rate_by_run,
                            plot_deposition_rate_vs_percent_remaining,
                            plot_deposition_rate_vs_time,
                            plot_parameters_vs_time,
                            plot_percent_remaining_vs_time,
                            plot_thickness_vs_time, save_run_events,
                            save_summary_stats_by_run)
from pvd_fileparser.cli_tables import (
    create_process_module_parameters_table,
    create_process_module_run_event_overview_table,
    create_process_module_wafer_overview_table, create_run_events_alarms_table,
    create_run_events_overview_table)

console = Console(record=True)
click.rich_click.SHOW_ARGUMENTS = True


@click.group()
@click.version_option(__version__)
def cli():
    """Command line interface for pvd-fileparser.
    pvd-fileparser is a tool that analyzes and extracts data from Physical Vapor Deposition (PVD) log files.
    """
    pass


@cli.command(name="parse-dlg")
@click.argument(
    "filepaths",
    nargs=-1,
    required=True,
    type=click.Path(exists=True, file_okay=True, dir_okay=False, path_type=Path),
)
@click.option(
    "--output-format",
    type=click.Choice(["csv", "json"]),
    default="csv",
    show_default=True,
    help="Output file format.",
)
@click.option(
    "--output-dir",
    type=click.Path(file_okay=False, dir_okay=True, writable=True, path_type=Path),
    default=Path.home() / ".pvd-fileparser",
    show_default=True,
    help="Output directory.",
)
def parse_dlg(
    filepaths: List[click.Path],
    output_format: str,
    output_dir: click.Path,
) -> None:
    """Parse PVD Data Log (DLG) files and save output as CSV or JSON."""
    for filepath in filepaths:
        filepath = filepath.resolve()
        console.print(f"\nParsing file: {filepath}\n")

        run_events = parse_dlg_file(filepath)

        console.print(create_run_events_overview_table(run_events))
        console.print(create_process_module_parameters_table(run_events))
        console.print(create_process_module_run_event_overview_table(run_events))
        console.print(create_process_module_wafer_overview_table(run_events))
        console.print(create_run_events_alarms_table(run_events))

        data_log_filename = run_events[0].header.data_log_filename or "output"
        output_dir_child = output_dir / Path(data_log_filename).stem
        output_dir_child.mkdir(parents=True, exist_ok=True)

        output_path = save_run_events(run_events, output_format, output_dir_child)
        # save_summary_stats_by_run(run_events, output_dir_child)

        html_path = output_path.with_suffix(".html")
        console.save_html(html_path)

        console.print(f"Saved parsed output to: [green]{output_path}[/green]")
        console.print(f"Saved HTML summary to: [green]{html_path}[/green]")


@cli.command(name="plot-dlg")
@click.argument(
    "filepath", type=click.Path(exists=True, file_okay=True, path_type=Path)
)
@click.option(
    "--output-dir",
    type=click.Path(file_okay=False, dir_okay=True, writable=True, path_type=Path),
    default=Path.home() / ".pvd-fileparser",
    show_default=True,
)
def plot_dlg(filepath, output_dir):
    """Plot PVD Data Log (DLG) files and save output as PNG images."""
    filepath = filepath.resolve()
    console.print(f"\nPlotting analytics for file: {filepath}\n")

    run_events = parse_dlg_file(filepath)

    data_log_filename = run_events[0].header.data_log_filename or "output"
    output_dir_child = output_dir / Path(data_log_filename).stem
    output_dir_child.mkdir(parents=True, exist_ok=True)

    plot_percent_remaining_vs_time(run_events, output_dir_child)
    plot_thickness_vs_time(run_events, output_dir_child)
    plot_deposition_rate_vs_time(run_events, output_dir_child)
    plot_deposition_rate_by_run(run_events, output_dir_child)
    plot_deposition_rate_vs_percent_remaining(run_events, output_dir_child)
    plot_parameters_vs_time(run_events, output_dir_child)

    console.print(f"Saved plots to: [green]{output_dir_child}[/green]")


if __name__ == "__main__":
    try:
        cli()
    except Exception as error:
        click.echo(f"Application encountered an error: {error}", err=True)
        exit(1)
