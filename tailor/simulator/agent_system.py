import time
from typing import List, Dict, Tuple, Optional, Any
from .models import (
    TelemetryData,
    AgentAction,
    AgentAlert,
    DefectStatus,
    SystemSafetyState,
    AgentConfig,
    AgentAvatar,
    AgentState,
)
from .uv_press_simulator import UVPressSimulator


class BaseAgent:
    """Base class for autonomous domain agents."""
    def __init__(self, name: str, codename: str, domain: str, avatar_icon: str, color_hex: str):
        self.name = name
        self.codename = codename
        self.domain = domain
        self.avatar_icon = avatar_icon
        self.color_hex = color_hex
        self.state = AgentState.MONITORING
        self.thought = f"Monitoring {domain} process parameters..."
        self.actions_count = 0

    def get_avatar(self) -> AgentAvatar:
        return AgentAvatar(
            id=self.codename.lower(),
            name=self.name,
            codename=self.codename,
            role=self.domain,
            avatar_icon=self.avatar_icon,
            color_hex=self.color_hex,
            current_state=self.state,
            thought_bubble=self.thought,
            actions_count=self.actions_count,
            last_action_time=time.time()
        )


class UVCuringAgent(BaseAgent):
    """
    [PWR] Volt - Power & Energy Optimizer Agent
    Monitors UV lamp power and irradiance. Adjusts wattage to guarantee polymerization.
    """
    def __init__(self):
        super().__init__(
            name="UV-Curing-Agent",
            codename="Volt",
            domain="UV Power & Curing",
            avatar_icon="[PWR]",
            color_hex="#00f2fe"
        )

    def evaluate(self, telemetry: TelemetryData, config: AgentConfig) -> Tuple[List[AgentAction], List[AgentAlert]]:
        actions: List[AgentAction] = []
        alerts: List[AgentAlert] = []

        target_intensity = config.target_uv_intensity
        min_safe_intensity = 300.0

        if telemetry.uv_intensity_mw_cm2 < min_safe_intensity:
            deficit = target_intensity - telemetry.uv_intensity_mw_cm2
            power_boost = min(4.0, max(1.0, deficit / 20.0))

            # Apply Eco Mode modifier
            if config.eco_mode == "ECO_SAVER":
                power_boost *= 0.7
            elif config.eco_mode == "MAX_PERFORMANCE":
                power_boost *= 1.3

            if telemetry.power_kw + power_boost <= config.max_power_limit_kw:
                actions.append(AgentAction(
                    agent_name=self.name,
                    action_type="SET_POWER",
                    target_parameter="power_kw",
                    delta_value=power_boost,
                    reason=f"Volt detected sub-optimal UV irradiance ({telemetry.uv_intensity_mw_cm2} mW/cm²). Boosting lamp output by +{power_boost:.1f} kW ({config.eco_mode} mode)."
                ))
                self.actions_count += 1
                self.state = AgentState.OPTIMIZING
                self.thought = f"[PWR] Irradiance deficit detected! Boosting UV lamp output by +{power_boost:.1f} kW."
            else:
                self.state = AgentState.ALERT
                self.thought = f"[!] Max power limit reached ({config.max_power_limit_kw} kW). Throttling press speed recommended."
        else:
            self.state = AgentState.MONITORING
            self.thought = f"[PWR] UV Curing optimal ({telemetry.uv_intensity_mw_cm2:.1f} mW/cm²). Power draw balanced."

        return actions, alerts


class FountainChemistryAgent(BaseAgent):
    """
    [CHM] Alchemist - Dampening Fluid Chemist Agent
    Monitors dampening solution pH and conductivity to maintain ink-water balance.
    """
    def __init__(self):
        super().__init__(
            name="Fountain-Chemistry-Agent",
            codename="Alchemist",
            domain="Dampening Chemistry",
            avatar_icon="[CHM]",
            color_hex="#ff007f"
        )

    def evaluate(self, telemetry: TelemetryData, config: AgentConfig) -> Tuple[List[AgentAction], List[AgentAlert]]:
        actions: List[AgentAction] = []
        alerts: List[AgentAlert] = []

        target_ph = config.target_ph_setpoint

        if telemetry.ph < 4.80:
            ph_delta = (target_ph - telemetry.ph) * config.dosing_sensitivity
            actions.append(AgentAction(
                agent_name=self.name,
                action_type="DOSE_BUFFER",
                target_parameter="ph",
                delta_value=ph_delta * 0.8,
                reason=f"Alchemist detected acidic pH ({telemetry.ph:.2f}). Dosing buffer solution to restore target pH ({target_ph})."
            ))
            self.actions_count += 1
            self.state = AgentState.OPTIMIZING
            self.thought = f"[CHM] Acidic pH detected ({telemetry.ph:.2f}). Dosing buffer to prevent emulsification."
        elif telemetry.ph > 5.50:
            ph_delta = (telemetry.ph - target_ph) * config.dosing_sensitivity
            actions.append(AgentAction(
                agent_name=self.name,
                action_type="DOSE_FOUNTAIN_CONCENTRATE",
                target_parameter="ph",
                delta_value=-ph_delta * 0.8,
                reason=f"Alchemist detected alkaline pH ({telemetry.ph:.2f}). Dosing acid concentrate."
            ))
            self.actions_count += 1
            self.state = AgentState.OPTIMIZING
            self.thought = f"[CHM] Alkaline pH detected ({telemetry.ph:.2f}). Dosing acid concentrate."
        elif telemetry.conductivity_us_cm > config.max_conductivity_limit:
            cond_reduction = 1800.0 - telemetry.conductivity_us_cm
            actions.append(AgentAction(
                agent_name=self.name,
                action_type="FLUSH_FRESHWATER",
                target_parameter="conductivity_us_cm",
                delta_value=cond_reduction * 0.7,
                reason=f"Alchemist detected high conductivity ({telemetry.conductivity_us_cm:.0f} µS/cm). Injecting fresh RO water."
            ))
            self.actions_count += 1
            self.state = AgentState.OPTIMIZING
            self.thought = f"[H2O] Conductivity spike ({telemetry.conductivity_us_cm:.0f} µS/cm). Flushing fresh RO water."
        else:
            self.state = AgentState.MONITORING
            self.thought = f"[CHM] Fountain solution chemistry balanced (pH {telemetry.ph:.2f}, {telemetry.conductivity_us_cm:.0f} µS/cm)."

        return actions, alerts


class ThermalControlAgent(BaseAgent):
    """
    [SFT] Aegis - Environmental & Safety Guard Agent
    Monitors press roller and lamp cooling loops to prevent thermal drift.
    """
    def __init__(self):
        super().__init__(
            name="Thermal-Control-Agent",
            codename="Aegis",
            domain="Thermal & Safety",
            avatar_icon="[SFT]",
            color_hex="#10b981"
        )

    def evaluate(self, telemetry: TelemetryData, config: AgentConfig) -> Tuple[List[AgentAction], List[AgentAlert]]:
        actions: List[AgentAction] = []
        alerts: List[AgentAlert] = []

        if telemetry.roller_temp_c > config.max_roller_temp_limit_c:
            temp_delta = (20.5 - telemetry.roller_temp_c) * config.chiller_gain
            actions.append(AgentAction(
                agent_name=self.name,
                action_type="INCREASE_CHILLER_FLOW",
                target_parameter="roller_temp_c",
                delta_value=temp_delta * 0.8,
                reason=f"Aegis detected roller overheating ({telemetry.roller_temp_c:.1f} °C > {config.max_roller_temp_limit_c}°C limit). Boosting chiller coolant flow."
            ))
            self.actions_count += 1
            self.state = AgentState.OPTIMIZING
            self.thought = f"[SFT] Roller overheating ({telemetry.roller_temp_c:.1f} °C). Maximizing chiller circulation flow."
        else:
            self.state = AgentState.MONITORING
            self.thought = f"[SFT] Thermal loops safe (Roller: {telemetry.roller_temp_c:.1f} °C, Lamp: {telemetry.uv_lamp_temp_c:.1f} °C)."

        return actions, alerts


class VisionQualityAgent(BaseAgent):
    """
    [QUA] Argus - Vision Quality & Substrate Profiler Agent
    Evaluates optical line inspection feeds and flags defect confidence levels.
    """
    def __init__(self):
        super().__init__(
            name="Vision-Quality-Agent",
            codename="Argus",
            domain="Optical Quality Inspection",
            avatar_icon="[QUA]",
            color_hex="#ffb703"
        )

    def evaluate(self, telemetry: TelemetryData, config: AgentConfig) -> Tuple[List[AgentAction], List[AgentAlert]]:
        actions: List[AgentAction] = []
        alerts: List[AgentAlert] = []

        if telemetry.defect_status != DefectStatus.NORMAL:
            self.state = AgentState.ALERT
            self.thought = f"[QUA] Defect Alert: {telemetry.defect_status.value} (Confidence: {telemetry.defect_confidence * 100:.0f}%)."

            if config.auto_halt_on_defect and telemetry.defect_confidence * 100 >= config.defect_sensitivity_pct:
                actions.append(AgentAction(
                    agent_name=self.name,
                    action_type="REDUCE_SPEED",
                    target_parameter="press_speed_sph",
                    delta_value=-3000.0,
                    reason=f"Argus triggered auto-halt protection for defect {telemetry.defect_status.value}."
                ))
                self.actions_count += 1
        else:
            self.state = AgentState.MONITORING
            self.thought = f"[QUA] Optical inline camera scanning stock... Print quality 100% nominal."

        return actions, alerts


class SupervisorAgent:
    """
    [SUP] Maestro - Master Press Operations Supervisor Agent
    Synthesizes all agent avatars and coordinates press operations.
    """
    def __init__(self):
        self.curing_agent = UVCuringAgent()
        self.chemistry_agent = FountainChemistryAgent()
        self.thermal_agent = ThermalControlAgent()
        self.vision_agent = VisionQualityAgent()
        
        self.codename = "Maestro"
        self.avatar_icon = "[SUP]"
        self.color_hex = "#f59e0b"
        self.state = AgentState.MONITORING
        self.thought = "Maestro harmonizing multi-agent process control loops..."
        self.log_history: List[Dict[str, Any]] = []

    def get_avatar(self) -> AgentAvatar:
        return AgentAvatar(
            id="maestro",
            name="Supervisor-Agent",
            codename=self.codename,
            role="Master Supervisor Orchestrator",
            avatar_icon=self.avatar_icon,
            color_hex=self.color_hex,
            current_state=self.state,
            thought_bubble=self.thought,
            actions_count=len(self.log_history),
            last_action_time=time.time()
        )

    def process_telemetry(
        self, simulator: UVPressSimulator, telemetry: TelemetryData, config: AgentConfig
    ) -> Tuple[TelemetryData, List[Dict[str, Any]], List[AgentAvatar]]:
        all_actions: List[AgentAction] = []
        all_alerts: List[AgentAlert] = []

        # Run specialized agents
        for agent in [self.curing_agent, self.chemistry_agent, self.thermal_agent, self.vision_agent]:
            actions, alerts = agent.evaluate(telemetry, config)
            all_actions.extend(actions)
            all_alerts.extend(alerts)

        # Apply corrective actions
        executed_logs: List[Dict[str, Any]] = []
        for action in all_actions:
            simulator.apply_agent_action(action)
            log_entry = {
                "timestamp": time.time(),
                "agent": action.agent_name,
                "action": action.action_type,
                "target": action.target_parameter,
                "reason": action.reason,
            }
            executed_logs.append(log_entry)
            self.log_history.append(log_entry)

        if len(all_actions) > 0:
            self.state = AgentState.OPTIMIZING
            self.thought = f"[SUP] Maestro coordinated {len(all_actions)} agent action(s). Press parameters stabilized."
        else:
            self.state = AgentState.MONITORING
            self.thought = "[SUP] All 5 autonomous agent control loops running in perfect harmony."

        avatars = [
            self.curing_agent.get_avatar(),
            self.thermal_agent.get_avatar(),
            self.chemistry_agent.get_avatar(),
            self.vision_agent.get_avatar(),
            self.get_avatar(),
        ]

        if len(self.log_history) > 200:
            self.log_history = self.log_history[-200:]

        return telemetry, executed_logs, avatars


class MultiAgentSystem:
    """Wrapper encapsulating simulator and multi-agent controller execution."""
    def __init__(self, simulator: Optional[UVPressSimulator] = None):
        self.simulator = simulator or UVPressSimulator()
        self.supervisor = SupervisorAgent()
        self.config = AgentConfig()

    def step(self, dt: float = 1.0) -> Tuple[TelemetryData, List[Dict[str, Any]], List[AgentAvatar]]:
        telemetry = self.simulator.step(dt)
        telemetry, logs, avatars = self.supervisor.process_telemetry(self.simulator, telemetry, self.config)
        return telemetry, logs, avatars

