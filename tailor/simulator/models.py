"""
Data Models and Types for Lumen AgentOps Simulator & Multi-Agent Framework
"""

import time
from enum import Enum
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class DefectStatus(str, Enum):
    NORMAL = "NORMAL"
    UNCURED_INK = "UNCURED_INK"             # UV lamp power too low -> wet ink / smearing
    INK_EMULSIFICATION = "INK_EMULSIFICATION" # pH dropped too low or conductivity out of bounds
    SCUMMING_TONING = "SCUMMING_TONING"       # pH too high or dampening solution deficit
    THERMAL_HAZE = "THERMAL_HAZE"             # Roller temp overheated -> ink viscosity drop
    LAMP_DEGRADATION = "LAMP_DEGRADATION"     # UV lamp efficiency failing overtime


class SystemSafetyState(str, Enum):
    OPTIMAL = "OPTIMAL"
    ATTENTION = "ATTENTION"
    CRITICAL = "CRITICAL"
    EMERGENCY_STOP = "EMERGENCY_STOP"


class FaultType(str, Enum):
    NONE = "NONE"
    UV_LAMP_POWER_DROP = "UV_LAMP_POWER_DROP"
    PH_ACID_SPIKE = "PH_ACID_SPIKE"
    CONDUCTIVITY_DRIFT = "CONDUCTIVITY_DRIFT"
    ROLLER_CHILLER_FAILURE = "ROLLER_CHILLER_FAILURE"
    LAMP_OVERHEAT = "LAMP_OVERHEAT"


class TelemetryData(BaseModel):
    timestamp: float = Field(default_factory=time.time)
    press_speed_sph: float = 12000.0
    power_kw: float = 18.0
    power_pct: float = 72.0
    uv_intensity_mw_cm2: float = 360.0
    uv_lamp_temp_c: float = 42.0
    ph: float = 5.15
    conductivity_us_cm: float = 1800.0
    solution_temp_c: float = 11.5
    roller_temp_c: float = 20.5
    defect_status: DefectStatus = DefectStatus.NORMAL
    defect_confidence: float = 0.98
    active_fault: FaultType = FaultType.NONE
    safety_state: SystemSafetyState = SystemSafetyState.OPTIMAL
    system_health_pct: float = 100.0

    def to_dict(self) -> Dict[str, Any]:
        return self.model_dump()


class FaultInjection(BaseModel):
    fault_type: FaultType
    severity: float = Field(default=1.0, ge=0.0, le=1.0)  # 0.0 to 1.0
    duration_sec: float = Field(default=30.0, gt=0.0)
    started_at: float = Field(default_factory=time.time)

    def is_active(self, current_time: float) -> bool:
        return (current_time - self.started_at) < self.duration_sec


class AgentAction(BaseModel):
    agent_name: str
    action_type: str
    target_parameter: str
    delta_value: float
    reason: str
    timestamp: float = Field(default_factory=time.time)


class AgentAlert(BaseModel):
    agent_name: str
    severity: str  # "INFO", "WARNING", "CRITICAL"
    message: str
    suggested_action: Optional[str] = None
    timestamp: float = Field(default_factory=time.time)


class AgentState(str, Enum):
    MONITORING = "MONITORING"
    ANALYZING = "ANALYZING"
    OPTIMIZING = "OPTIMIZING"
    ALERT = "ALERT"


class AgentConfig(BaseModel):
    # Volt (Power Agent)
    target_uv_intensity: float = 360.0
    eco_mode: str = "BALANCED"  # ECO_SAVER, BALANCED, MAX_PERFORMANCE
    max_power_limit_kw: float = 25.0

    # Aegis (Environmental Safety Agent)
    max_roller_temp_limit_c: float = 26.0
    chiller_gain: float = 1.0
    safety_mode: str = "ADAPTIVE_COOLING"  # STRICT_HALT, ADAPTIVE_COOLING, WARNING_ONLY

    # Alchemist (Dampening Fluid Agent)
    target_ph_setpoint: float = 5.15
    dosing_sensitivity: float = 1.0
    max_conductivity_limit: float = 2200.0

    # Argus (Vision Quality Agent)
    defect_sensitivity_pct: float = 85.0
    auto_halt_on_defect: bool = False

    # Maestro (Master Supervisor)
    orchestration_mode: str = "SEQUENTIAL"  # SEQUENTIAL, PARALLEL, HIERARCHICAL_OVERRIDE
    conflict_strategy: str = "SAFETY_FIRST"  # SAFETY_FIRST, QUALITY_FIRST, THROUGHPUT_FIRST


class AgentAvatar(BaseModel):
    id: str
    name: str
    codename: str
    role: str
    avatar_icon: str
    color_hex: str
    current_state: AgentState = AgentState.MONITORING
    thought_bubble: str = "Monitoring telemetry stream..."
    actions_count: int = 0
    last_action_time: float = Field(default_factory=time.time)


class WorkflowNode(BaseModel):
    node_id: str
    label: str
    status: str  # IDLE, ACTIVE, ALERT
    active_value: str

