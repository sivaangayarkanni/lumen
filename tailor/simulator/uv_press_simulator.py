"""
Core UV Press Simulator Class for Offset UV Printing Process Control
Generates realistic multi-sensor telemetry (Power, Temp, pH, Conductivity, UV Intensity, Defect Status).
"""

import time
import math
import random
from typing import Optional, List, Dict, Any

from .config import PRESS_CONFIG
from .models import (
    TelemetryData,
    DefectStatus,
    SystemSafetyState,
    FaultType,
    FaultInjection,
    AgentAction,
)


class UVPressSimulator:
    """
    Simulates physical dynamics and sensor telemetry for an industrial Offset UV Printing Press.
    
    Sensors modeled:
    - UV Lamp Power (kW & %)
    - UV Irradiance / Intensity (mW/cm²)
    - UV Lamp Temperature (°C)
    - Dampening Solution pH
    - Dampening Solution Conductivity (µS/cm)
    - Dampening Solution Temperature (°C)
    - Thermal Roller Temperature (°C)
    - Press Speed (Sheets Per Hour - SPH)
    - Defect Status & Vision Inspection Confidence Score
    """

    def __init__(self, seed: Optional[int] = None):
        if seed is not None:
            random.seed(seed)

        self.config = PRESS_CONFIG
        self.reset()

    def reset(self) -> None:
        """Reset press simulator state to normal baseline operating conditions."""
        self.sim_time: float = time.time()
        self.running: bool = True
        
        # State variables
        uv_cfg = self.config["uv_curing"]
        damp_cfg = self.config["dampening_solution"]
        roller_cfg = self.config["thermal_roller"]

        self.power_kw: float = uv_cfg["target_power_kw"]
        self.uv_intensity_mw_cm2: float = uv_cfg["target_intensity_mw_cm2"]
        self.uv_lamp_temp_c: float = uv_cfg["target_lamp_temp_c"]

        self.ph: float = damp_cfg["target_ph"]
        self.conductivity_us_cm: float = damp_cfg["target_conductivity_us_cm"]
        self.solution_temp_c: float = damp_cfg["target_solution_temp_c"]

        self.roller_temp_c: float = roller_cfg["target_roller_temp_c"]
        self.press_speed_sph: float = self.config["press_info"]["nominal_speed_sph"]

        self.active_faults: List[FaultInjection] = []
        self.defect_status: DefectStatus = DefectStatus.NORMAL
        self.defect_confidence: float = 0.98
        self.safety_state: SystemSafetyState = SystemSafetyState.OPTIMAL
        self.current_substrate: str = "COATED_GLOSS"

    def set_substrate_profile(self, profile_key: str) -> None:
        """Apply a substrate preset (COATED_GLOSS, UNCOATED_OFFSET, METALLIC_FOIL, POLYETHYLENE_FILM)."""
        from .config import SUBSTRATE_PROFILES
        if profile_key in SUBSTRATE_PROFILES:
            prof = SUBSTRATE_PROFILES[profile_key]
            self.current_substrate = profile_key
            self.power_kw = prof["target_power_kw"]
            self.uv_intensity_mw_cm2 = prof["target_intensity_mw_cm2"]
            self.press_speed_sph = prof["recommended_speed_sph"]
            self.ph = prof["target_ph"]
            self.roller_temp_c = prof["target_roller_temp_c"]

    def inject_fault(self, fault_type: FaultType, severity: float = 1.0, duration_sec: float = 30.0) -> None:
        """Inject a fault into the simulator to test multi-agent resilience."""
        fault = FaultInjection(
            fault_type=fault_type,
            severity=max(0.0, min(1.0, severity)),
            duration_sec=duration_sec,
            started_at=time.time()
        )
        # Remove any existing fault of same type
        self.active_faults = [f for f in self.active_faults if f.fault_type != fault_type]
        self.active_faults.append(fault)

    def apply_agent_action(self, action: AgentAction) -> None:
        """Apply corrective control signal from an autonomous agent."""
        param = action.target_parameter
        delta = action.delta_value

        if param == "power_kw":
            self.power_kw = max(8.0, min(25.0, self.power_kw + delta))
        elif param == "ph":
            self.ph = max(4.0, min(6.5, self.ph + delta))
        elif param == "conductivity_us_cm":
            self.conductivity_us_cm = max(1000.0, min(3000.0, self.conductivity_us_cm + delta))
        elif param == "roller_temp_c":
            self.roller_temp_c = max(15.0, min(35.0, self.roller_temp_c + delta))
        elif param == "press_speed_sph":
            self.press_speed_sph = max(4000.0, min(16000.0, self.press_speed_sph + delta))

    def step(self, dt: float = 1.0) -> TelemetryData:
        """
        Advance physics simulation by dt seconds and return current TelemetryData snapshot.
        """
        current_time = time.time()
        self.sim_time = current_time

        # 1. Clean expired faults
        self.active_faults = [f for f in self.active_faults if f.is_active(current_time)]

        # 2. Evaluate active fault multipliers
        uv_power_mult = 1.0
        ph_bias = 0.0
        cond_bias = 0.0
        chiller_effective = 1.0
        lamp_heat_bias = 0.0
        primary_fault = FaultType.NONE

        for fault in self.active_faults:
            primary_fault = fault.fault_type
            if fault.fault_type == FaultType.UV_LAMP_POWER_DROP:
                uv_power_mult -= (0.45 * fault.severity)  # drop power by up to 45%
            elif fault.fault_type == FaultType.PH_ACID_SPIKE:
                ph_bias -= (1.0 * fault.severity)          # drop pH dramatically -> emulsification
            elif fault.fault_type == FaultType.CONDUCTIVITY_DRIFT:
                cond_bias += (500.0 * fault.severity)      # spike conductivity -> scumming
            elif fault.fault_type == FaultType.ROLLER_CHILLER_FAILURE:
                chiller_effective -= (0.8 * fault.severity) # chiller failed -> roller overheating
            elif fault.fault_type == FaultType.LAMP_OVERHEAT:
                lamp_heat_bias += (20.0 * fault.severity)

        # 3. Physics equations & Thermal dynamics
        uv_cfg = self.config["uv_curing"]
        damp_cfg = self.config["dampening_solution"]
        roller_cfg = self.config["thermal_roller"]

        # Effective UV Power & Irradiance
        effective_power_kw = self.power_kw * uv_power_mult
        base_intensity = effective_power_kw * uv_cfg["intensity_per_kw"]
        # Add thermal efficiency drop if lamp overheats (> 55°C)
        lamp_heat_penalty = max(0.0, (self.uv_lamp_temp_c - 55.0) * 4.0)
        self.uv_intensity_mw_cm2 = max(0.0, base_intensity - lamp_heat_penalty)

        # Lamp Temperature dynamics (approaches equilibrium based on power and cooling)
        target_lamp_temp = 35.0 + (effective_power_kw * 0.5) + lamp_heat_bias
        self.uv_lamp_temp_c += (target_lamp_temp - self.uv_lamp_temp_c) * (0.1 * dt)

        # Roller Temperature dynamics (heat generated by press speed, cooled by chiller)
        speed_heat = (self.press_speed_sph / 12000.0) * 3.0
        chiller_cooling = 2.5 * chiller_effective
        target_roller_temp = roller_cfg["target_roller_temp_c"] + speed_heat - chiller_cooling + (3.0 if chiller_effective < 0.5 else 0.0)
        self.roller_temp_c += (target_roller_temp - self.roller_temp_c) * (0.05 * dt)

        # Dampening pH dynamics (slow drift towards equilibrium + bias)
        target_ph = damp_cfg["target_ph"] + ph_bias
        self.ph += (target_ph - self.ph) * (0.25 * dt)

        # Dampening Conductivity dynamics
        target_cond = damp_cfg["target_conductivity_us_cm"] + cond_bias
        self.conductivity_us_cm += (target_cond - self.conductivity_us_cm) * (0.08 * dt)

        # 4. Add sensor noise (realistic precision tolerances)
        noisy_power_kw = max(0.0, round(effective_power_kw + random.gauss(0, 0.08), 2))
        noisy_power_pct = max(0.0, min(100.0, round((noisy_power_kw / uv_cfg["max_power_kw"]) * 100.0, 1)))
        noisy_uv_intensity = max(0.0, round(self.uv_intensity_mw_cm2 + random.gauss(0, 2.5), 1))
        noisy_lamp_temp = round(self.uv_lamp_temp_c + random.gauss(0, 0.15), 1)
        noisy_ph = round(self.ph + random.gauss(0, damp_cfg["ph_noise_std"]), 2)
        noisy_cond = round(self.conductivity_us_cm + random.gauss(0, damp_cfg["cond_noise_std"]), 1)
        noisy_sol_temp = round(self.solution_temp_c + random.gauss(0, 0.1), 1)
        noisy_roller_temp = round(self.roller_temp_c + random.gauss(0, 0.1), 1)
        noisy_speed = round(self.press_speed_sph + random.gauss(0, 15.0), 0)

        # 5. Defect Classification & Quality Vision Model
        self._evaluate_defects_and_safety(noisy_uv_intensity, noisy_ph, noisy_cond, noisy_roller_temp, noisy_lamp_temp)

        # 6. Compute Health Index (0 - 100%)
        health_score = self._compute_system_health(
            noisy_uv_intensity, noisy_ph, noisy_cond, noisy_roller_temp, noisy_lamp_temp
        )

        return TelemetryData(
            timestamp=current_time,
            press_speed_sph=noisy_speed,
            power_kw=noisy_power_kw,
            power_pct=noisy_power_pct,
            uv_intensity_mw_cm2=noisy_uv_intensity,
            uv_lamp_temp_c=noisy_lamp_temp,
            ph=noisy_ph,
            conductivity_us_cm=noisy_cond,
            solution_temp_c=noisy_sol_temp,
            roller_temp_c=noisy_roller_temp,
            defect_status=self.defect_status,
            defect_confidence=round(self.defect_confidence, 2),
            active_fault=primary_fault,
            safety_state=self.safety_state,
            system_health_pct=health_score
        )

    def _evaluate_defects_and_safety(
        self, uv_intensity: float, ph: float, cond: float, roller_temp: float, lamp_temp: float
    ) -> None:
        """Determine optical vision defect status based on physics boundaries."""
        uv_cfg = self.config["uv_curing"]
        damp_cfg = self.config["dampening_solution"]
        roller_cfg = self.config["thermal_roller"]

        # Default normal
        self.defect_status = DefectStatus.NORMAL
        self.defect_confidence = round(0.95 + random.uniform(0.0, 0.04), 2)
        self.safety_state = SystemSafetyState.OPTIMAL

        # Check conditions
        if uv_intensity < uv_cfg["min_safe_intensity_mw_cm2"]:
            self.defect_status = DefectStatus.UNCURED_INK
            severity_factor = (uv_cfg["min_safe_intensity_mw_cm2"] - uv_intensity) / 100.0
            self.defect_confidence = min(0.99, 0.88 + severity_factor * 0.1)
            self.safety_state = SystemSafetyState.ATTENTION if uv_intensity > 240.0 else SystemSafetyState.CRITICAL

        elif ph < damp_cfg["min_safe_ph"]:
            self.defect_status = DefectStatus.INK_EMULSIFICATION
            self.defect_confidence = 0.94
            self.safety_state = SystemSafetyState.CRITICAL

        elif ph > damp_cfg["max_safe_ph"] or cond > damp_cfg["max_safe_conductivity_us_cm"]:
            self.defect_status = DefectStatus.SCUMMING_TONING
            self.defect_confidence = 0.91
            self.safety_state = SystemSafetyState.ATTENTION

        elif roller_temp > roller_cfg["max_safe_roller_temp_c"]:
            self.defect_status = DefectStatus.THERMAL_HAZE
            self.defect_confidence = 0.89
            self.safety_state = SystemSafetyState.CRITICAL if roller_temp > 28.0 else SystemSafetyState.ATTENTION

        elif lamp_temp > uv_cfg["max_lamp_temp_c"]:
            self.defect_status = DefectStatus.LAMP_DEGRADATION
            self.defect_confidence = 0.96
            self.safety_state = SystemSafetyState.CRITICAL

    def _compute_system_health(
        self, uv_intensity: float, ph: float, cond: float, roller_temp: float, lamp_temp: float
    ) -> float:
        """Compute overall system health index percentage (100% = optimal)."""
        uv_target = self.config["uv_curing"]["target_intensity_mw_cm2"]
        ph_target = self.config["dampening_solution"]["target_ph"]
        cond_target = self.config["dampening_solution"]["target_conductivity_us_cm"]
        roller_target = self.config["thermal_roller"]["target_roller_temp_c"]

        uv_health = max(0.0, 100.0 - (abs(uv_intensity - uv_target) / uv_target) * 100.0)
        ph_health = max(0.0, 100.0 - (abs(ph - ph_target) / ph_target) * 300.0)
        cond_health = max(0.0, 100.0 - (abs(cond - cond_target) / cond_target) * 150.0)
        roller_health = max(0.0, 100.0 - max(0.0, roller_temp - roller_target) * 15.0)

        overall = (uv_health * 0.35) + (ph_health * 0.25) + (cond_health * 0.20) + (roller_health * 0.20)
        return round(max(0.0, min(100.0, overall)), 1)
