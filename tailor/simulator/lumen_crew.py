"""
Lumen AgentOps - CrewAI Multi-Agent Process Orchestration
Connects all 5 domain agents under the Master Supervisor to execute autonomous UV press control cycles.
"""

try:
    from crewai import Task, Crew, Process
    CREWAI_AVAILABLE = True
except ImportError:
    CREWAI_AVAILABLE = False

from simulator.uv_press_simulator import UVPressSimulator
from simulator.models import FaultType
from simulator.crew_agents import (
    power_optimizer_agent,
    environmental_safety_agent,
    dampening_fluid_agent,
    vision_quality_agent,
    master_supervisor_agent
)


def build_lumen_crew(telemetry: dict):
    """
    Builds a CrewAI orchestrator connecting all 5 agents under the Master Supervisor
    using current press telemetry input.
    """
    if not CREWAI_AVAILABLE:
        class FallbackCrew:
            def kickoff(self):
                return (
                    f"[Lumen Master Supervisor Fallback Directive]\n"
                    f"Press Snapshot -> Health: {telemetry['system_health_pct']}%, Safety: {telemetry['safety_state']}, "
                    f"UV Intensity: {telemetry['uv_intensity_mw_cm2']} mW/cm², pH: {telemetry['ph']}, Fault: {telemetry['active_fault']}.\n"
                    f"Autonomous closed-loop domain controllers active. (Note: Install 'crewai' via `pip install crewai` to enable full CrewAI LLM orchestration)."
                )
        return FallbackCrew()

    # 1. Power & Energy Optimization Task
    task_power = Task(
        description=(
            f"Analyze UV Lamp Power ({telemetry['power_kw']} kW, {telemetry['power_pct']}%) and "
            f"UV Intensity ({telemetry['uv_intensity_mw_cm2']} mW/cm²). Recommend power adjustments "
            f"to guarantee full ink polymerization above 300 mW/cm² with optimal energy efficiency."
        ),
        expected_output="UV lamp power recommendation and energy optimization strategy.",
        agent=power_optimizer_agent
    )

    # 2. Environmental & Safety Monitoring Task
    task_safety = Task(
        description=(
            f"Evaluate UV Lamp Temperature ({telemetry['uv_lamp_temp_c']} °C) and Roller Temperature "
            f"({telemetry['roller_temp_c']} °C). Assess thermal drift risks and chiller loop efficiency."
        ),
        expected_output="Thermal risk evaluation and chiller coolant circulation commands.",
        agent=environmental_safety_agent
    )

    # 3. Dampening Fluid Chemistry Task
    task_chemistry = Task(
        description=(
            f"Inspect Dampening Solution pH ({telemetry['ph']}) and Conductivity ({telemetry['conductivity_us_cm']} µS/cm). "
            f"Detect emulsification risk (pH < 4.8) or scumming risk (pH > 5.5 / Cond > 2200 µS/cm) and specify chemical dosing."
        ),
        expected_output="Dampening solution buffer/concentrate dosing plan.",
        agent=dampening_fluid_agent
    )

    # 4. Vision Quality & Substrate Profiling Task
    task_vision = Task(
        description=(
            f"Analyze optical vision status ({telemetry['defect_status']}) with confidence ({telemetry['defect_confidence'] * 100:.0f}%). "
            f"Correlate defects with current press speed ({telemetry['press_speed_sph']} SPH) and substrate curing requirements."
        ),
        expected_output="Defect diagnostic report and vision quality classification.",
        agent=vision_quality_agent
    )

    # 5. Master Supervisor Orchestration Task
    task_supervisor = Task(
        description=(
            f"Synthesize reports from all domain agents for press telemetry snapshot (Health: {telemetry['system_health_pct']}%, "
            f"Safety State: {telemetry['safety_state']}, Active Fault: {telemetry['active_fault']}). "
            f"Resolve any conflicting agent directives, issue final control setpoints, and update system safety state."
        ),
        expected_output="Master press control directive and multi-agent execution summary.",
        agent=master_supervisor_agent
    )

    # Create Crew connecting all 5 agents under hierarchical or sequential process
    lumen_crew = Crew(
        agents=[
            power_optimizer_agent,
            environmental_safety_agent,
            dampening_fluid_agent,
            vision_quality_agent,
            master_supervisor_agent
        ],
        tasks=[task_power, task_safety, task_chemistry, task_vision, task_supervisor],
        process=Process.sequential,
        verbose=True
    )

    return lumen_crew


def run_sample_process_cycle():
    """
    Executes a complete process control cycle:
    1. Initializes UVPressSimulator
    2. Injects a sample UV Lamp Power Drop fault
    3. Samples telemetry
    4. Runs the 5-agent CrewAI orchestration cycle
    """
    print("=" * 70)
    print("  LUMEN AGENTOPS - SAMPLE CREWAI MULTI-AGENT PROCESS CYCLE")
    print("=" * 70)

    # Initialize simulator & inject process fault
    simulator = UVPressSimulator(seed=101)
    print("\n[Simulator] Injecting fault: UV_LAMP_POWER_DROP (Severity: 1.0)...")
    simulator.inject_fault(FaultType.UV_LAMP_POWER_DROP, severity=1.0, duration_sec=30.0)

    # Advance physics simulation step
    telemetry = simulator.step(dt=2.0).to_dict()
    print(f"\n[Telemetry Snapshot] Health: {telemetry['system_health_pct']}% | "
          f"Power: {telemetry['power_kw']} kW | UV Intensity: {telemetry['uv_intensity_mw_cm2']} mW/cm² | "
          f"pH: {telemetry['ph']} | Defect Status: {telemetry['defect_status']}")

    # Build and execute Crew
    print("\n[CrewAI] Initializing Crew with 5 Agents under Master Supervisor...")
    crew = build_lumen_crew(telemetry)

    print("\n[CrewAI] Executing Process Cycle Tasks...")
    result = crew.kickoff()

    print("\n" + "=" * 70)
    print("  CREWAI PROCESS CYCLE COMPLETE - MASTER SUPERVISOR DIRECTIVE")
    print("=" * 70)
    print(result)

    return result


if __name__ == "__main__":
    run_sample_process_cycle()
