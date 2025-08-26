"""Module for data models."""

from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel


class PMParams(BaseModel):
    initial_constant: Optional[float] = None
    linear_constant: Optional[float] = None
    parabolic_constant: Optional[float] = None
    one_percent_usage: Optional[float] = None
    max_power: Optional[float] = None
    power_ratio: Optional[float] = None
    wafer_count: Optional[int] = None
    material: Optional[str] = None


class Header(BaseModel):
    date: Optional[str]
    data_log_filename: Optional[str]
    user: Optional[str]
    load_lock: Optional[str]
    comment: Optional[str]
    pm1: Optional[PMParams] = None
    pm2: Optional[PMParams] = None
    pm3: Optional[PMParams] = None
    pm4: Optional[PMParams] = None


class DataRow(BaseModel):
    sequence: Optional[str]
    wafer_number: Optional[int]
    flow: Optional[str]
    process_module: Optional[str]
    process_type: Optional[str]
    recipe: Optional[str]
    alarm_or_normal: Optional[str]
    log_time: Optional[datetime]
    pressure_1: Optional[float]
    pressure_2: Optional[float]
    time: Optional[float]
    thickness: Optional[float]
    temperature: Optional[float]
    argon: Optional[float]
    react_1: Optional[float]
    react_2: Optional[float]
    cathode_power: Optional[int]
    cathode_1_voltage: Optional[float]
    cathode_1_current: Optional[int]
    cathode_2_voltage: Optional[float]
    cathode_2_current: Optional[int]
    anode_voltage: Optional[float]
    anode_current: Optional[int]
    substrate_forward_power: Optional[int]
    substrate_reflected_power: Optional[int]
    substrate_bias_voltage: Optional[float]
    percent_remaining_1: Optional[float]
    percent_remaining_2: Optional[float]


class RunEvent(BaseModel):
    header: Header
    data: List[DataRow]
    alarms: List[str]
