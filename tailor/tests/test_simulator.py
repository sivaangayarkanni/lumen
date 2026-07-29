"""
Unit Tests for Lumen AgentOps UV Press Simulator & Multi-Agent System
"""

import pytest
from simulator import (
    UVPressSimulator,
    MultiAgentSystem,
    TelemetryData,
    DefectStatus,
    SystemSafetyState,
    FaultType
)


def test_simulator_baseline_initialization():
    """Verify simulator resets to nominal baseline values."""
    sim = UVPressSimulator(seed=42)
    telemetry = sim.step(dt=1.0)

    assert telemetry.power_kw == pytest.approx(18.0, abs=0.5)
    assert telemetry.uv_intensity_mw_cm2 == pytest.approx(360.0, abs=10.0)
    assert telemetry.ph == pytest.approx(5.15, abs=0.1)
    assert telemetry.conductivity_us_cm == pytest.approx(1800.0, abs=50.0)
    assert telemetry.defect_status == DefectStatus.NORMAL
    assert telemetry.safety_state == SystemSafetyState.OPTIMAL
    assert telemetry.system_health_pct > 90.0


def test_uv_power_drop_fault_and_curing_agent():
    """Verify UV lamp power drop triggers Uncured Ink defect and Curing Agent intervention."""
    mas = MultiAgentSystem(simulator=UVPressSimulator(seed=42))

    # Inject power drop fault
    mas.simulator.inject_fault(FaultType.UV_LAMP_POWER_DROP, severity=1.0, duration_sec=10.0)

    # Step forward to let fault take effect
    telemetry, logs, avatars = mas.step(dt=2.0)

    # Verify defect triggered
    assert telemetry.active_fault == FaultType.UV_LAMP_POWER_DROP
    assert telemetry.defect_status == DefectStatus.UNCURED_INK
    assert telemetry.safety_state in [SystemSafetyState.ATTENTION, SystemSafetyState.CRITICAL]

    # Verify Agent responded with corrective power boost
    assert len(logs) > 0
    curing_actions = [l for l in logs if l["agent"] == "UV-Curing-Agent"]
    assert len(curing_actions) > 0
    assert curing_actions[0]["action"] == "SET_POWER"


def test_ph_acid_spike_fault_and_chemistry_agent():
    """Verify acidic pH drop triggers Fountain Chemistry Agent response."""
    mas = MultiAgentSystem(simulator=UVPressSimulator(seed=42))

    # Inject pH acid spike
    mas.simulator.inject_fault(FaultType.PH_ACID_SPIKE, severity=1.5, duration_sec=10.0)

    # Step simulator multiple steps for drift
    all_logs = []
    for _ in range(8):
        telemetry, logs, avatars = mas.step(dt=1.0)
        all_logs.extend(logs)

    # Verify Fountain Chemistry Agent took corrective action to restore pH balance
    chem_actions = [l for l in all_logs if l["agent"] == "Fountain-Chemistry-Agent"]
    assert len(chem_actions) > 0
    assert chem_actions[0]["action"] == "DOSE_BUFFER"


def test_reset_functionality():
    """Verify simulator reset restores optimal health and clears faults."""
    sim = UVPressSimulator(seed=42)
    sim.inject_fault(FaultType.ROLLER_CHILLER_FAILURE, severity=1.0, duration_sec=30.0)
    sim.step(dt=5.0)

    # Reset
    sim.reset()
    t_after = sim.step(dt=1.0)

    assert t_after.active_fault == FaultType.NONE
    assert t_after.defect_status == DefectStatus.NORMAL
    assert t_after.safety_state == SystemSafetyState.OPTIMAL


def test_substrate_profile_selection():
    """Verify changing substrate presets updates press operational parameters."""
    sim = UVPressSimulator(seed=42)
    sim.set_substrate_profile("METALLIC_FOIL")

    t = sim.step(dt=1.0)
    assert t.power_kw == pytest.approx(23.5, abs=0.5)
    assert t.uv_intensity_mw_cm2 == pytest.approx(470.0, abs=15.0)
    assert t.press_speed_sph == pytest.approx(8500.0, abs=50.0)


if __name__ == "__main__":
    pytest.main(["-v", __file__])

