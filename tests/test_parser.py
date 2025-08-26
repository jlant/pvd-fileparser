"""Test module for parser."""

from pathlib import Path

import pytest
from pvd_fileparser.models import RunEvent
from pvd_fileparser.parser import parse_dlg_file


def test_parse_sample_file(tmp_path: Path):
    sample_content = """Date: Fri Jan  3 19:04:38 2025  DataLog File: sample.dlg  User: sysadmin LoadLock: CM1
PM1 Etch:                                                                                                            | Wafer Count 22568 |
PM3 Target:  Initial 820   | Linear 1.80000 | Parabolic 0.0360000 | 1% usage 200000 | Max Power 10   | Power Ratio 1.60000 | Wafer Count 72    | Material AlGW241001VR1000
Comment: IB 295 Batch 1

PM34_50Al_Mask,1,PM3_50Al_Mask,PM1,Etch,1A,N,01/03/25 19:28:03, 0.00000, 0.00000, 2.0,****, 0.4, 0.0, 0.0, 0, 0.0, 50, 7.0, 0,
>Alarm , WPM3 MODULE_DOWN  Fri Jan 03 19:08:30 2025
"""

    test_file = tmp_path / "sample.dlg"
    test_file.write_text(sample_content)

    run_events = parse_dlg_file(test_file)

    assert isinstance(run_events, list)
    assert len(run_events) == 1

    event = run_events[0]
    assert isinstance(event, RunEvent)

    # Header assertions
    assert event.header.date == "2025-01-03T19:04:38"
    assert event.header.user == "sysadmin"
    assert event.header.data_log_filename == "sample.dlg"

    # PM metadata
    assert event.header.pm1 is not None
    assert event.header.pm1.wafer_count == 22568
    assert event.header.pm3 is not None
    assert event.header.pm3.initial_constant == 820.0

    # Data rows
    assert len(event.data) == 1
    assert event.data[0].sequence == "PM34_50Al_Mask"
    assert event.data[0].wafer_number == 1

    # Alarms
    assert len(event.alarms) == 1
    assert "WPM3 MODULE_DOWN" in event.alarms[0]
