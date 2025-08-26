"""data_field_specs module"""

DLG_FILE_DATA_FIELD_SPECS = {
    "sequence": str,
    "wafer_number": int,
    "flow": str,
    "process_module": str,
    "process_type": str,
    "recipe": str,
    "alarm_or_normal": str,
    "log_time": "datetime",
    "pressure_1": float,
    "pressure_2": float,
    "time": float,
    "thickness": float,
    "temperature": float,
    "argon": float,
    "react_1": float,
    "react_2": float,
    "cathode_power": int,
    "cathode_1_voltage": float,
    "cathode_1_current": int,
    "cathode_2_voltage": float,
    "cathode_2_current": int,
    "anode_voltage": float,
    "anode_current": int,
    "substrate_forward_power": int,
    "substrate_reflected_power": int,
    "substrate_bias_voltage": float,
    "percent_remaining_1": float,
    "percent_remaining_2": float,
}

DLG_FILE_DATA_FIELD_NAMES = list(DLG_FILE_DATA_FIELD_SPECS.keys())
