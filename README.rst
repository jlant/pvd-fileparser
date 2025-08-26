pvd-fileparser
==============

*pvd-fileparser is a tool that analyzes and extracts data from Physical Vapor Deposition (PVD) machines.*


Installation
------------

Create a virtual environment

.. code:: bash

   python -m venv venv

Activate the virtual environment

.. code:: bash

   source venv/bin/activate

Install the Python package using ``pip`` with the ``pyproject.toml`` file in the current
working directory:

.. code:: bash

   python -m pip install .


Usage
-----

Command Line Interface (CLI)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~
The Python package has a command line interface with a help menu that shows how to use
the package from the command line:

.. code:: bash
   pvd-fileparser --help

    Usage: pvd-fileparser [OPTIONS] COMMAND [ARGS]...

    Command line interface for pvd-fileparser. pvd-fileparser is a tool that analyzes and extracts data from Physical Vapor
    Deposition (PVD) machines.

   ╭─ Options ─────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
   │ --version      Show the version and exit.                                                                             │
   │ --help         Show this message and exit.                                                                            │
   ╰───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
   ╭─ Commands ────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
   │ parse-dlg         Parse PVD Data Log (DLG) files and save output as CSV or JSON.                                      │
   ╰───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯

You can also run the command line interface with:

.. code:: bash

   python -m pvd_fileparser --help


Each command has its own help menu.

The following is the help menu for the `parse-dlg` command:

.. code:: bash

   pvd-fileparser parse-dlg --help

    Usage: pvd-fileparser parse-dlg [OPTIONS] FILEPATHS...

    Parse PVD Data Log (DLG) files and save output as CSV or JSON.

   ╭─ Arguments ───────────────────────────────────────────────────────────────────────────────────────────────────────────╮
   │ *  FILEPATHS    FILE  [required]                                                                                      │
   ╰───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
   ╭─ Options ─────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
   │ --output-format    [csv|json]  Output file format. [default: csv]                                                     │
   │ --output-dir       DIRECTORY   Output directory. [default: /home/jlant/.pvd-fileparser]                               │
   │ --help                         Show this message and exit.                                                            │
   ╰───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯

Example
~~~~~~~
The following is an example of parsing a file:

.. code:: bash
   pvd-fileparser parse-dlg tests/test-files/sample-pvd-dlg-file-order-line-34087787-0-part-1.dlg
   Parsing file: /home/jlant/01-projects/code/pvd-fileparser/tests/test-files/sample-pvd-dlg-file-order-line-34087787-0-part-1.dlg
                                       Run Events Overview
   ┏━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┓
   ┃ Run Event ┃ Date                ┃ Data Log File  ┃ User     ┃ Load Lock ┃ Comment        ┃
   ┡━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━━━━━┩
   │ 1         │ 2025-01-07T06:57:43 │ 34087787-0.dlg │ sysadmin │ CM1       │ IB295 batch15  │
   │ 2         │ 2025-01-07T11:28:19 │ 34087787-0.dlg │ sysadmin │ CM1       │ IB295 BATCH 16 │
   │ 3         │ 2025-01-07T13:12:49 │ 34087787-0.dlg │ sysadmin │ CM1       │ IB295 Batch 17 │
   │ 4         │ 2025-01-07T15:52:50 │ 34087787-0.dlg │ sysadmin │ CM1       │ IB295 Batch 18 │
   │ 5         │ 2025-01-07T17:24:49 │ 34087787-0.dlg │ sysadmin │ CM1       │ IB295 Batch19  │
   └───────────┴─────────────────────┴────────────────┴──────────┴───────────┴────────────────┘
                                                                                     Process Module Parameters
   ┏━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━━┳━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┓
   ┃ Run Event ┃ Date                ┃ Process Module ┃ Initial Constant ┃ Linear Constant ┃ Parabolic Constant ┃ One Percent Usage ┃ Max Power ┃ Power Ratio ┃ Wafer Count ┃ Material         ┃
   ┡━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━━╇━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━┩
   │ 1         │ 2025-01-07T06:57:43 │ pm1            │ None             │ None            │ None               │ None              │ None      │ None        │ 22844       │ None             │
   │ 1         │ 2025-01-07T06:57:43 │ pm3            │ 820.0            │ 1.053           │ 0.036              │ 200000.0          │ 10.0      │ 1.6         │ 243         │ AlGW241001VR1000 │
   │ 1         │ 2025-01-07T06:57:43 │ pm4            │ 780.0            │ 1.8             │ 0.036              │ 200000.0          │ 10.0      │ 1.6         │ 42          │ Al-GW240501-001  │
   │ 2         │ 2025-01-07T11:28:19 │ pm1            │ None             │ None            │ None               │ None              │ None      │ None        │ 22858       │ None             │
   │ 2         │ 2025-01-07T11:28:19 │ pm3            │ 820.0            │ 1.053           │ 0.036              │ 200000.0          │ 10.0      │ 1.6         │ 250         │ AlGW241001VR1000 │
   │ 2         │ 2025-01-07T11:28:19 │ pm4            │ 780.0            │ 1.8             │ 0.036              │ 200000.0          │ 10.0      │ 1.6         │ 49          │ Al-GW240501-001  │
   │ 3         │ 2025-01-07T13:12:49 │ pm1            │ None             │ None            │ None               │ None              │ None      │ None        │ 22870       │ None             │
   │ 3         │ 2025-01-07T13:12:49 │ pm3            │ 820.0            │ 1.053           │ 0.036              │ 200000.0          │ 10.0      │ 1.6         │ 256         │ AlGW241001VR1000 │
   │ 3         │ 2025-01-07T13:12:49 │ pm4            │ 780.0            │ 1.8             │ 0.036              │ 200000.0          │ 10.0      │ 1.6         │ 55          │ Al-GW240501-001  │
   │ 4         │ 2025-01-07T15:52:50 │ pm1            │ None             │ None            │ None               │ None              │ None      │ None        │ 22884       │ None             │
   │ 4         │ 2025-01-07T15:52:50 │ pm3            │ 820.0            │ 1.053           │ 0.036              │ 200000.0          │ 10.0      │ 1.6         │ 263         │ AlGW241001VR1000 │
   │ 4         │ 2025-01-07T15:52:50 │ pm4            │ 780.0            │ 1.8             │ 0.036              │ 200000.0          │ 10.0      │ 1.6         │ 62          │ Al-GW240501-001  │
   │ 5         │ 2025-01-07T17:24:49 │ pm1            │ None             │ None            │ None               │ None              │ None      │ None        │ 22894       │ None             │
   │ 5         │ 2025-01-07T17:24:49 │ pm3            │ 820.0            │ 1.053           │ 0.036              │ 200000.0          │ 10.0      │ 1.6         │ 268         │ AlGW241001VR1000 │
   │ 5         │ 2025-01-07T17:24:49 │ pm4            │ 780.0            │ 1.8             │ 0.036              │ 200000.0          │ 10.0      │ 1.6         │ 67          │ Al-GW240501-001  │
   └───────────┴─────────────────────┴────────────────┴──────────────────┴─────────────────┴────────────────────┴───────────────────┴───────────┴─────────────┴─────────────┴──────────────────┘
                                                                                           Process Module Run Event Overview
   ┏━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━┓
   ┃           ┃                ┃              ┃                ┃               ┃              ┃                    ┃                    ┃          ┃ Start Percent      ┃ End Percent        ┃ Target Percentage  ┃
   ┃ Run Event ┃ Process Module ┃ Process Type ┃ Sequence       ┃ Flow          ┃ Recipe       ┃ Start Log Time     ┃ End Log Time       ┃ Run Time ┃ Remaining          ┃ Remaining          ┃ Used               ┃
   ┡━━━━━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━┩
   │ 1         │ pm1            │ Etch         │ PM34_50Al_Mask │ PM3_50Al_Mask │ 1A           │ 2025-01-07         │ 2025-01-07         │ 1:11:49  │ None               │ None               │ None               │
   │           │                │              │                │               │              │ 07:21:11           │ 08:33:00           │          │                    │                    │                    │
   │ 1         │ pm3            │ Sputter      │ PM34_50Al_Mask │ PM3_50Al_Mask │ 50Al_FS_Mask │ 2025-01-07         │ 2025-01-07         │ 1:18:42  │ 45.3               │ 43.5               │ 1.8                │
   │           │                │              │                │               │              │ 07:09:23           │ 08:28:05           │          │                    │                    │                    │
   │ 1         │ pm4            │ Sputter      │ PM34_50Al_Mask │ PM4_50Al_Mask │ 50Al_FS_Mask │ 2025-01-07         │ 2025-01-07         │ 1:18:00  │ 89.5               │ 87.7               │ 1.8                │
   │           │                │              │                │               │              │ 07:32:06           │ 08:50:06           │          │                    │                    │                    │
   │ 2         │ pm1            │ Etch         │ PM34_50Al_Mask │ PM3_50Al_Mask │ 1A           │ 2025-01-07         │ 2025-01-07         │ 1:12:37  │ None               │ None               │ None               │
   │           │                │              │                │               │              │ 11:51:46           │ 13:04:23           │          │                    │                    │                    │
   │ 2         │ pm3            │ Sputter      │ PM34_50Al_Mask │ PM3_50Al_Mask │ 50Al_FS_Mask │ 2025-01-07         │ 2025-01-07         │ 1:19:40  │ 43.4               │ 41.6               │ 1.8                │
   │           │                │              │                │               │              │ 11:39:59           │ 12:59:39           │          │                    │                    │                    │
   │ 2         │ pm4            │ Sputter      │ PM34_50Al_Mask │ PM4_50Al_Mask │ 50Al_FS_Mask │ 2025-01-07         │ 2025-01-07         │ 1:18:52  │ 87.5               │ 85.7               │ 1.8                │
   │           │                │              │                │               │              │ 12:02:42           │ 13:21:34           │          │                    │                    │                    │
   │ 3         │ pm1            │ Etch         │ PM34_50Al_Mask │ PM3_50Al_Mask │ 1A           │ 2025-01-07         │ 2025-01-07         │ 1:13:35  │ None               │ None               │ None               │
   │           │                │              │                │               │              │ 13:36:18           │ 14:49:53           │          │                    │                    │                    │
   │ 3         │ pm3            │ Sputter      │ PM34_50Al_Mask │ PM3_50Al_Mask │ 50Al_FS_Mask │ 2025-01-07         │ 2025-01-07         │ 1:20:48  │ 41.6               │ 39.7               │ 1.9                │
   │           │                │              │                │               │              │ 13:24:31           │ 14:45:19           │          │                    │                    │                    │
   │ 3         │ pm4            │ Sputter      │ PM34_50Al_Mask │ PM4_50Al_Mask │ 50Al_FS_Mask │ 2025-01-07         │ 2025-01-07         │ 1:19:54  │ 85.7               │ 83.9               │ 1.8                │
   │           │                │              │                │               │              │ 13:47:14           │ 15:07:08           │          │                    │                    │                    │
   │ 4         │ pm1            │ Etch         │ PM34_50Al_Mask │ PM3_50Al_Mask │ 1A           │ 2025-01-07         │ 2025-01-07         │ 1:01:36  │ None               │ None               │ None               │
   │           │                │              │                │               │              │ 16:16:18           │ 17:17:54           │          │                    │                    │                    │
   │ 4         │ pm3            │ Sputter      │ PM34_50Al_Mask │ PM3_50Al_Mask │ 50Al_FS_Mask │ 2025-01-07         │ 2025-01-07         │ 1:10:00  │ 39.6               │ 38.1               │ 1.5                │
   │           │                │              │                │               │              │ 16:04:30           │ 17:14:30           │          │                    │                    │                    │
   │ 4         │ pm4            │ Sputter      │ PM34_50Al_Mask │ PM4_50Al_Mask │ 50Al_FS_Mask │ 2025-01-07         │ 2025-01-07         │ 1:08:01  │ 83.8               │ 82.3               │ 1.5                │
   │           │                │              │                │               │              │ 16:27:13           │ 17:35:14           │          │                    │                    │                    │
   │ 5         │ pm1            │ Etch         │ PM34_50Al_Mask │ PM3_50Al_Mask │ 1A           │ 2025-01-07         │ 2025-01-07         │ 1:15:22  │ None               │ None               │ None               │
   │           │                │              │                │               │              │ 17:48:19           │ 19:03:41           │          │                    │                    │                    │
   │ 5         │ pm3            │ Sputter      │ PM34_50Al_Mask │ PM3_50Al_Mask │ 50Al_FS_Mask │ 2025-01-07         │ 2025-01-07         │ 1:22:58  │ 38.1               │ 36.3               │ 1.8                │
   │           │                │              │                │               │              │ 17:36:31           │ 18:59:29           │          │                    │                    │                    │
   │ 5         │ pm4            │ Sputter      │ PM34_50Al_Mask │ PM4_50Al_Mask │ 50Al_FS_Mask │ 2025-01-07         │ 2025-01-07         │ 1:21:47  │ 82.3               │ 80.4               │ 1.9                │
   │           │                │              │                │               │              │ 17:59:17           │ 19:21:04           │          │                    │                    │                    │
   └───────────┴────────────────┴──────────────┴────────────────┴───────────────┴──────────────┴────────────────────┴────────────────────┴──────────┴────────────────────┴────────────────────┴────────────────────┘
   Parsed file saved to: /home/jlant/.pvd-fileparser/pvd-fileparser-34087787-0.csv


Library
~~~~~~~
The Python package can be used as a library:

.. code:: python

   >>> from pvd_fileparser import pvd_fileparser
   >>> filepath = "/home/jlant/01-projects/code/pvd-fileparser/tests/test-files/sample-pvd-dlg-file-mini.dlg"
   >>> run_events = pvd_fileparser.parse_dlg_file(filepath)
   >>> print(len(run_events))
   2
   >>> print(run_events[0]["header"])
   {'date': '2025-01-03T19:04:38', 'data_log_filename': '34087787_0.dlg', 'user': 'sysadmin', 'load_lock': 'CM1', 'pm1_etch': {'wafer_count': 22568}, 'pm3_target': {'initial_constant': 820.0, 'linear_constant': 1.8, 'parabolic_constant': 0.036, 'one_percent_usage': 200000.0, 'max_power': 10.0, 'power_ratio': 1.6, 'wafer_count': 72.0, 'material': 'AlGW241001VR1000'}, 'pm4_target': {'initial_constant': 780.0, 'linear_constant': 0.458, 'parabolic_constant': 0.036, 'one_percent_usage': 200000.0, 'max_power': 10.0, 'power_ratio': 1.2, 'wafer_count': 253.0, 'material': 'Al-GW241001-025'}, 'comment': 'IB 295 Batch 1'}
   >>> print(run_events[0]["header"]["date"])
   2025-01-03T19:04:38
   >>> print(run_events[0]["header"]["data_log_filename"])
   34087787_0.dlg
   >>> print(run_events[0]["header"]["pm3_target"])
   {'initial_constant': 820.0, 'linear_constant': 1.8, 'parabolic_constant': 0.036, 'one_percent_usage': 200000.0, 'max_power': 10.0, 'power_ratio': 1.6, 'wafer_count': 72.0, 'material': 'AlGW241001VR1000'}
   >>> print(run_events[0]["header"]["pm3_target"]["power_ratio"])
   1.6
   >>> print(run_events[0]["data"])
   [{'sequence': 'PM34_50Al_Mask', 'wafer_number': 1, 'flow': 'PM3_50Al_Mask', 'process_module': 'PM1', 'process_type': 'Etch', 'recipe': '1A', 'alarm_or_normal': 'N', 'log_time': datetime.datetime(2025, 1, 3, 19, 28, 3), 'pressure_1': 0.0, 'pressure_2': 0.0, 'time': 2.0, 'thickness': None, 'temperature': 0.4, 'argon': 0.0, 'react_1': 0.0, 'react_2': 0.0, 'cathode_power': 0, 'cathode_1_voltage': 50.0, 'cathode_1_current': 7, 'cathode_2_voltage': 0.0, 'cathode_2_current': None, 'anode_voltage': None, 'anode_current': None, 'substrate_forward_power': None, 'substrate_reflected_power': None, 'substrate_bias_voltage': None, 'percent_remaining_1': None, 'percent_remaining_2': None}, {'sequence': 'PM34_50Al_Mask', 'wafer_number': 1, 'flow': 'PM3_50Al_Mask', 'process_module': 'PM3', 'process_type': 'Sputter', 'recipe': '50Al_FS_Mask', 'alarm_or_normal': 'N', 'log_time': datetime.datetime(2025, 1, 3, 19, 16, 17), 'pressure_1': 0.0, 'pressure_2': 0.0, 'time': 2.1, 'thickness': 0.0, 'temperature': 22.0, 'argon': 0.0, 'react_1': 0.0, 'react_2': 0.0, 'cathode_power': 2, 'cathode_1_voltage': -1.0, 'cathode_1_current': 0, 'cathode_2_voltage': -2.0, 'cathode_2_current': 0, 'anode_voltage': 45.0, 'anode_current': 0, 'substrate_forward_power': 1, 'substrate_reflected_power': 0, 'substrate_bias_voltage': 0.0, 'percent_remaining_1': 80.4, 'percent_remaining_2': None}]
   >>> print(run_events[0]["data"][-1]["percent_remaining_1"])
   80.4
   >>> print(run_events[0]["alarms"])
   ['>Alarm , PM3 MODULE_DOWN Check Controller Communication & Cables., Fri Jan 03 19:08:30 2025']
   >>> from pathlib import Path
   >>> output_dir = Path("/home/jlant/01-projects/code/pvd-fileparser/tests/test-files/")
   >>> pvd_fileparser.save_run_events(run_events, output_format="json", output_dir=output_dir)
   PosixPath('/home/jlant/01-projects/code/pvd-fileparser/tests/test-files/pvd-fileparser-34087787_0.json')
   >>> pvd_fileparser.save_run_events(run_events, output_format="csv", output_dir=output_dir)
   PosixPath('/home/jlant/01-projects/code/pvd-fileparser/tests/test-files/pvd-fileparser-34087787_0.csv')


Authors
-------

Development Lead
~~~~~~~~~~~~~~~~
* Jeremiah Lant, jeremiah.lant@samtec.com

Contributors
~~~~~~~~~~~~
*
