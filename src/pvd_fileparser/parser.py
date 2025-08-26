"""Main module for pvd_fileparser"""

import logging
import re
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from pvd_fileparser.data_field_specs import (DLG_FILE_DATA_FIELD_NAMES,
                                             DLG_FILE_DATA_FIELD_SPECS)
from pvd_fileparser.models import DataRow, Header, PMParams, RunEvent
from pvd_fileparser.utils import (convert_to_datetime, convert_to_float,
                                  convert_to_int)

# Configure logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def parse_header_date(text: str) -> Optional[str]:
    """Parse date and time part from header.

    Sample date from header line:
        Thu Mar 27 00:15:05 2025

    Datetime string format:
        %a - Abbreviated weekday name
        %b - Abbreviated month name
        %d - Day of the month as a zero-padded decimal number (or %-d for no padding)
        %H - Hour (24-hour clock)
        %M - Minute
        %S - Second
        %Y - Year with century
    """
    pattern = r"(\w{3})\s+(\w{3})\s+(\d{1,2})\s+(\d{2}:\d{2}:\d{2})\s+(\d{4})"
    match = re.search(pattern, text)
    if match:
        weekday, month, day, time, year = match.groups()
        datetime_str = f"{weekday} {month} {day} {time} {year}"
        dt = convert_to_datetime(datetime_str, "%a %b %d %H:%M:%S %Y")

        return dt.isoformat() if dt else None
    return None


def parse_header_lines(header_lines: List[str]) -> Header:
    """Parse the header part of a section of a DLG file."""
    header_data: Dict[str, Any] = {}
    for line in header_lines:
        if line.startswith("Date:"):
            date_line_pattern = r"Date:\s+(.*?)\s+DataLog File:\s+(.*?)\s+User:\s+(.*?)\s+Load[L|l]ock:\s*(.*)"
            match = re.search(date_line_pattern, line)
            if match:
                header_data["date"] = parse_header_date(match.group(1))
                header_data["data_log_filename"] = match.group(2)
                header_data["user"] = match.group(3)
                header_data["load_lock"] = match.group(4)

        elif "Etch:" in line:
            etch_line_pattern = r"(\w+)\s+\w+:\s*\|\s*Wafer Count\s+(\d+)"
            match = re.search(etch_line_pattern, line)
            if match:
                pm = match.group(1).lower()
                header_data[pm] = PMParams(wafer_count=convert_to_int(match.group(2)))

        elif "Target:" in line:
            target_line_pattern = r"(\w+)\s+Target:"
            match = re.search(target_line_pattern, line)
            if match:
                pm = match.group(1).lower()
                fields_map = {
                    "initial_constant": r"Initial\s+([\d.]+)",
                    "linear_constant": r"Linear\s+([\d.]+)",
                    "parabolic_constant": r"Parabolic\s+([\d.]+)",
                    "one_percent_usage": r"1% usage\s+([\d.]+)",
                    "max_power": r"Max Power\s+([\d.]+)",
                    "power_ratio": r"Power Ratio\s+([\d.]+)",
                    "wafer_count": r"Wafer Count\s+([\d.]+)",
                    "material": r"Material\s+(.+)$",
                }
                pm_data = {}
                for key, pattern in fields_map.items():
                    match_field = re.search(pattern, line)
                    if match_field:
                        value = match_field.group(1).strip()
                        pm_data[key] = (
                            convert_to_float(value) if key != "material" else value
                        )
                header_data[pm] = PMParams(**pm_data)

        if line.startswith("Comment:"):
            comment_line_pattern = r"Comment:\s*(.*)"
            match = re.search(comment_line_pattern, line)
            if match:
                header_data["comment"] = match.group(1)

    return header_data


def convert_field_value(name: str, value: Optional[str]) -> Any:
    """Convert field values to appropriate data types."""
    if value in {None, "", "***", "****"}:
        return None
    dtype = DLG_FILE_DATA_FIELD_SPECS[name]
    if dtype == "datetime":
        return convert_to_datetime(date_string=value, date_format="%m/%d/%y %H:%M:%S")
    if dtype == int:
        # Handles string values with decimals, i.e. "50.0"
        return convert_to_int(convert_to_float(value))
    if dtype == float:
        return convert_to_float(value)
    else:
        return value


def parse_data_lines(data_lines: List[str]) -> Dict[str, List]:
    """Parse the data part of a section of a DLG file.

    Notes
    -----
    * If a row has too many fields, then the row will be trucated to match the number of field names.
    * If the row has too few fields, then the row will be padded with None to match the number of field names
    * Duplicated lines are removed with line ordering preserved and keeping the first occurrence
    """
    alarms = []
    data = []
    for line in data_lines:
        if "Alarm" in line:
            alarms.append(line)
        else:
            fields = [field.strip() for field in line.split(",") if field.strip()]

            fields = (fields + [None] * len(DLG_FILE_DATA_FIELD_NAMES))[
                : len(DLG_FILE_DATA_FIELD_NAMES)
            ]
            row_dict = {
                name: convert_field_value(name, value)
                for name, value in zip(DLG_FILE_DATA_FIELD_NAMES, fields)
            }
            data.append(DataRow(**row_dict))

    # Remove duplicated data rows
    seen = set()
    unique_data = []
    for row in data:
        row_key = tuple(sorted(row.model_dump().items()))
        if row_key not in seen:
            seen.add(row_key)
            unique_data.append(row)

    return {"data": unique_data, "alarms": alarms}


def parse_dlg_file(filepath: Path) -> List[RunEvent]:
    """Parse a PVD Data Log (DLG) File.

    PVD DLG files typically have multiple sections where each section
    corresponds to a single PVD run event. Each section has a header part and
    a data part. The header part contains metadata related to the PVD run event
    including the date and time of the PVD run event, the process modules used,
    and the process module specific PVD parameters used. The data part contains
    comma-separated rows of data specific the etching and sputtering processes.

    [PVD DLG File]
        [RUN EVENT 1 HEADER]

        [RUN EVENT 1 DATA]

        [RUN EVENT 2 HEADER]

        [RUN EVENT 2 DATA]

        .
        .
        .

    """
    with open(filepath, "r") as f:
        lines = f.readlines()

    run_events: List[RunEvent] = []
    headers, data_lines = [], []
    is_data = False

    for line in lines:
        line_stripped = line.strip()
        if "Date:" in line_stripped:
            if headers or data_lines:
                parsed = parse_data_lines(data_lines)
                run_events.append(
                    RunEvent(
                        header=parse_header_lines(headers),
                        data=parsed["data"],
                        alarms=parsed["alarms"],
                    )
                )
                headers, data_lines = [], []

            headers.append(line_stripped)
            is_data = False

        elif not line_stripped:
            is_data = True
        elif is_data:
            data_lines.append(line_stripped)
        else:
            headers.append(line_stripped)

    # Add last run event at the end of the file
    if headers or data_lines:
        parsed = parse_data_lines(data_lines)
        run_events.append(
            RunEvent(
                header=parse_header_lines(headers),
                data=parsed["data"],
                alarms=parsed["alarms"],
            )
        )

    return run_events


def main():
    """Main function."""
    pass


if __name__ == "__main__":
    main()
