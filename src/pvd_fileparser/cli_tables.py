"""Module for CLI tables."""

from typing import List

from rich.table import Table

from pvd_fileparser.models import RunEvent


def create_run_events_overview_table(run_events: List[RunEvent]) -> Table:
    """Create a table showing overview of the run events."""
    table = Table(title="Run Events Overview")
    table.add_column("Run Event", style="cyan")
    table.add_column("Date", style="cyan")
    table.add_column("Data Log File", style="cyan")
    table.add_column("User", style="cyan")
    table.add_column("Load Lock", style="cyan")
    table.add_column("Comment", style="cyan")

    for idx, run_event in enumerate(run_events, start=1):
        table.add_row(
            str(idx),
            run_event.header.date or "",
            run_event.header.data_log_filename or "",
            run_event.header.user or "",
            run_event.header.load_lock or "",
            run_event.header.comment or "",
        )

    return table


def create_process_module_parameters_table(run_events: List[RunEvent]) -> Table:
    """Create a table showing process module parameters."""
    table = Table(title="Process Module Parameters")
    table.add_column("Run Event", style="cyan")
    table.add_column("Date", style="cyan")
    table.add_column("Process Module", style="cyan")
    table.add_column("Initial Constant", style="cyan")
    table.add_column("Linear Constant", style="cyan")
    table.add_column("Parabolic Constant", style="cyan")
    table.add_column("One Percent Usage", style="cyan")
    table.add_column("Max Power", style="cyan")
    table.add_column("Power Ratio", style="cyan")
    table.add_column("Wafer Count", style="cyan")
    table.add_column("Material", style="cyan")

    for idx, run_event in enumerate(run_events, start=1):
        for key in run_event.header.__dict__.keys():
            if key.startswith("pm"):
                pm_params = getattr(run_event.header, key)
                if pm_params:
                    table.add_row(
                        str(idx),
                        run_event.header.date or "",
                        key.upper(),
                        str(pm_params.initial_constant) or "",
                        str(pm_params.linear_constant) or "",
                        str(pm_params.parabolic_constant) or "",
                        str(pm_params.one_percent_usage) or "",
                        str(pm_params.max_power) or "",
                        str(pm_params.power_ratio) or "",
                        str(pm_params.wafer_count) or "",
                        str(pm_params.material) or "",
                    )

    return table


def create_process_module_run_event_overview_table(run_events) -> Table:
    """Create a table showing overview of each run event for each process module."""
    table = Table(title="Process Module Run Event Overview")
    table.add_column("Run Event", style="cyan")
    table.add_column("Process Module", style="cyan")
    table.add_column("Process Type", style="cyan")
    table.add_column("Sequence", style="cyan")
    table.add_column("Flow", style="cyan")
    table.add_column("Recipe", style="cyan")
    table.add_column("Start Log Time", style="cyan")
    table.add_column("End Log Time", style="cyan")
    table.add_column("Run Time", style="cyan")
    table.add_column("Start % Remaining", style="cyan")
    table.add_column("End % Remaining", style="cyan")
    table.add_column("Target % Used", style="cyan")

    for idx, run_event in enumerate(run_events, start=1):
        process_module_groups = {}
        for row in run_event.data:
            process_module = row.process_module
            if process_module:
                process_module_groups.setdefault(process_module, []).append(row)

        for process_module, rows in process_module_groups.items():
            rows.sort(key=lambda r: r.log_time or "")
            start_row, end_row = rows[0], rows[-1]

            start_percent_remaining_index = -1
            end_percent_remaining_index = -1
            for index, row in enumerate(rows):
                if row.percent_remaining_1 is not None:
                    if start_percent_remaining_index == -1:
                        start_percent_remaining_index = index
                    end_percent_remaining_index = index

            start_percent_remaining_row = rows[start_percent_remaining_index]
            end_percent_remaining_row = rows[end_percent_remaining_index]
            start_percent_remaining = (
                start_percent_remaining_row.percent_remaining_1 or 0
            )
            end_percent_remaining = end_percent_remaining_row.percent_remaining_1 or 0

            runtime = (
                (end_row.log_time - start_row.log_time).total_seconds()
                if start_row.log_time and end_row.log_time
                else None
            )

            target_percent_used = (
                round(start_percent_remaining - end_percent_remaining, 1)
                if start_percent_remaining and end_percent_remaining
                else None
            )

            table.add_row(
                str(idx),
                process_module,
                start_row.process_type or "",
                start_row.sequence or "",
                start_row.flow or "",
                start_row.recipe or "",
                str(start_row.log_time),
                str(end_row.log_time),
                str(runtime) if runtime is not None else "",
                str(start_percent_remaining),
                str(end_percent_remaining),
                str(target_percent_used),
            )

    return table


def create_process_module_wafer_overview_table(run_events) -> Table:
    """Create a table showing a wafer level overview of each run event for each process module."""
    table = Table(title="Process Module Wafer Level Overview")
    table.add_column("Run Event", style="cyan")
    table.add_column("Process Module", style="cyan")
    table.add_column("Wafer Number", style="cyan")
    table.add_column("Total Time", style="cyan")
    table.add_column("Total Thickness", style="cyan")
    table.add_column("Deposition Rate", style="cyan")

    for idx, run_event in enumerate(run_events, start=1):
        wafer_map = {}
        for row in run_event.data:
            key = (row.process_module, row.wafer_number)
            wafer_map.setdefault(key, []).append(row)

        for (process_module, wafer_number), rows in wafer_map.items():
            rows.sort(key=lambda r: r.time or 0)
            end_row = rows[-1]
            total_time = end_row.time or 0
            total_thickness = end_row.thickness or 0
            deposition_rate = (
                round(total_thickness / total_time, 2) if total_time > 0 else None
            )

            table.add_row(
                str(idx),
                process_module or "",
                str(wafer_number),
                str(total_time),
                str(total_thickness),
                str(deposition_rate) if deposition_rate else "",
            )

    return table


def create_run_events_alarms_table(run_events) -> Table:
    """Create a table showing run event alarms."""
    table = Table(title="Alarms")
    table.add_column("Run Event", style="cyan")
    table.add_column("Alarm", style="bold red")

    for idx, run_event in enumerate(run_events, start=1):
        for alarm in run_event.alarms:
            table.add_row(
                str(idx),
                alarm,
            )

    return table
