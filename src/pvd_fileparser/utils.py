"""utils module for utility functions."""

import csv
import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Union

from pvd_fileparser.data_field_specs import DLG_FILE_DATA_FIELD_NAMES
from pvd_fileparser.models import RunEvent


def convert_to_int(value: Union[str, int, float, complex]) -> Union[int, None]:
    """Attempts to convert a value to an integer.

    If successful, the converted numeric value is returned, otherwise log the
    failure and return None.

    Parameters
    ----------
    value : str, int, float, complex
        The value to be converted

    Returns
    -------
        The integer representation of the value if successful, otherwise None

    Raises
    ------
    ValueError
        If value cannot be converted

    TypeError
        If value cannot be converted
    """
    try:
        return int(value)
    except ValueError as error:
        print(f"Error: cannot convert '{value}' to integer: {error}")
        return None
    except TypeError as error:
        print(f"Error: cannot convert '{value}' to integer: {error}.")
        return None


def convert_to_float(value: Union[str, int, float, complex]) -> Union[int, None]:
    """Attempts to convert a value to an float.

    If successful, the converted numeric value is returned, otherwise log the
    failure and return None.

    Parameters
    ----------
    value : str, int, float, complex
        The value to be converted

    Returns
    -------
        The float representation of the value if successful, otherwise None

    Raises
    ------
    ValueError
        If value cannot be converted

    TypeError
        If value cannot be converted
    """
    try:
        return float(value)
    except ValueError as error:
        print(f"Error: cannot convert '{value}' to float: {error}")
        return None
    except TypeError as error:
        print(f"Error: cannot convert '{value}' to float: {error}.")
        return None


def convert_to_datetime(date_string, date_format) -> Union[datetime, None]:
    """Attempts to convert a date string to a datetime object.

    If successful, the converted datetime value is returned, otherwise log the
    failure and return None.

    Parameters
    ----------
    date_string : str
        The date string to be converted

    date_format : str
        The date format the date string has

    Returns
    -------
        The datetime representation of the date_string if successful, otherwise None

    Raises
    ------
    ValueError
        If date_string cannot be converted

    TypeError
        If date_string cannot be converted
    """
    try:
        return datetime.strptime(date_string, date_format)
    except ValueError as error:
        print(
            f"Error: cannot convert '{date_string}' with format '{date_format}' to datetime: {error}"
        )
        return None
    except TypeError as error:
        print(
            f"Error: cannot convert '{date_string}' with format '{date_format}' to datetime: {error}"
        )
        return None


def encode_datetime_for_json(obj: Any) -> str:
    """Encode datetime objects to ISO strings for json.

    Used with json.dumps()
    """
    if isinstance(obj, datetime):
        return obj.isoformat()
    return str(obj)


def encode_datetime_for_csv(row: Dict[str, Union[str, int, float, datetime]]) -> str:
    """Encode datetime objects to ISO strings for csv."""
    return {
        key: (value.isoformat() if isinstance(value, datetime) else value)
        for key, value in row.items()
    }


class JsonDateTimeEncoder(json.JSONEncoder):
    """Encode datetime objects to ISO strings for json.

    Overrides the default() method to handle datetime objects appropriately.

    Used with json.dumps()
    """

    def default(self, obj):
        if isinstance(obj, datetime):
            return obj.isoformat()
        return super().default(obj)


def save_to_json(run_events, filepath):
    """Serialize run events to JSON using a custom datetime encoder."""
    with open(filepath, "w") as f:
        # json.dump(run_events, f, indent=2, default=utils.encode_datetime_for_json)
        json.dump(
            [run_event.dict() for run_event in run_events],
            f,
            indent=2,
            cls=JsonDateTimeEncoder,
        )


def save_to_csv(run_events, filepath):
    """Serialize run events to CSV using flat row expansion."""
    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=[
                "run",
                "date",
                "data_log_filename",
                "initial_constant",
                "linear_constant",
                "parabolic_constant",
                "one_percent_usage",
                "max_power",
                "power_ratio",
                "wafer_count",
                "material",
                *DLG_FILE_DATA_FIELD_NAMES,
            ],
        )
        writer.writeheader()

        for idx, run_event in enumerate(run_events, start=1):
            for row in run_event.data:
                pm_key = (row.process_module or "").lower()
                pm_params = getattr(run_event.header, pm_key, None)

                flat_row = {
                    "run": idx,
                    "date": run_event.header.date or "",
                    "data_log_filename": run_event.header.data_log_filename or "",
                    "initial_constant": getattr(pm_params, "initial_constant", ""),
                    "linear_constant": getattr(pm_params, "linear_constant", ""),
                    "parabolic_constant": getattr(pm_params, "parabolic_constant", ""),
                    "one_percent_usage": getattr(pm_params, "one_percent_usage", ""),
                    "max_power": getattr(pm_params, "max_power", ""),
                    "power_ratio": getattr(pm_params, "power_ratio", ""),
                    "wafer_count": getattr(pm_params, "wafer_count", ""),
                    "material": getattr(pm_params, "material", ""),
                    **encode_datetime_for_csv(row.dict()),
                }

                writer.writerow(flat_row)


def save_run_events(
    run_events: List[RunEvent],
    output_format: str,
    output_dir: Path,
) -> Path:
    """Save run events to disk in either JSON or CSV format."""
    output_file = (
        output_dir / f"{output_dir.name}_pvd_fileparser_data.{output_format.lower()}"
    )

    # Save the run events in the specified format
    if output_format.lower() == "json":
        save_to_json(run_events, output_file)
    elif output_format.lower() == "csv":
        save_to_csv(run_events, output_file)
    else:
        raise ValueError(
            f"Error: Unsupported output format '{output_format}', Supported output formats are [csv|json]"
        )

    return output_file
