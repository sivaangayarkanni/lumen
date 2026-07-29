"""
Lumen AgentOps - Complete Integrated Streamlit Web Application
Combines UV Press Simulator, Closed-Loop Multi-Agent Controllers, CrewAI Orchestrator, and Live Dashboard.
"""

import time
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

from simulator import (
    UVPressSimulator,
    MultiAgentSystem,
    TelemetryData,
    FaultType,
    DefectStatus,
    SystemSafetyState,
    PRESS_CONFIG
)
from simulator.lumen_crew import build_lumen_crew


# Page Configuration
st.set_page_config(
    page_title="UV Printing Control Platform | Enterprise Edition",
    page_icon="■",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'About': "Enterprise UV Printing Control & Monitoring Platform - Professional AI-Powered Solution"
    }
)

# Custom CSS styling for professional enterprise UI
st.markdown("""
<style>
    /* Global Theme */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #0f172a 100%);
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
    }
    
    /* Professional Card Design */
    .metric-card {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.95) 0%, rgba(15, 23, 42, 0.95) 100%);
        border: 1px solid rgba(148, 163, 184, 0.1);
        border-radius: 16px;
        padding: 24px;
        margin: 12px 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.4);
        backdrop-filter: blur(10px);
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }
    
    .metric-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 48px rgba(0, 242, 254, 0.15);
        border-color: rgba(0, 242, 254, 0.3);
    }
    
    /* Agent Card Professional */
    .agent-card {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.9) 0%, rgba(15, 23, 42, 0.9) 100%);
        border-left: 4px solid;
        border-radius: 12px;
        padding: 20px 24px;
        margin: 16px 0;
        transition: all 0.3s ease;
    }
    
    .agent-card:hover {
        background: linear-gradient(135deg, rgba(30, 41, 59, 1) 0%, rgba(15, 23, 42, 1) 100%);
        transform: translateX(4px);
    }
    
    .agent-card.power { border-left-color: #00f2fe; }
    .agent-card.safety { border-left-color: #10b981; }
    .agent-card.chemistry { border-left-color: #a855f7; }
    .agent-card.quality { border-left-color: #f59e0b; }
    .agent-card.cost { border-left-color: #06b6d4; }
    .agent-card.toxicity { border-left-color: #ef4444; }
    .agent-card.automation { border-left-color: #8b5cf6; }
    .agent-card.substrate { border-left-color: #ec4899; }
    
    /* Typography */
    .agent-name {
        font-size: 18px;
        font-weight: 700;
        letter-spacing: -0.02em;
        margin-bottom: 8px;
        color: #f1f5f9;
    }
    
    .agent-role {
        font-size: 13px;
        color: #94a3b8;
        line-height: 1.6;
        margin-bottom: 12px;
    }
    
    .agent-focus {
        font-size: 12px;
        color: #cbd5e1;
        background: rgba(15, 23, 42, 0.5);
        padding: 12px;
        border-radius: 8px;
        border-left: 2px solid rgba(0, 242, 254, 0.3);
        line-height: 1.7;
    }
    
    /* Status Indicators */
    .status-optimal {
        color: #10b981;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        font-size: 0.875rem;
    }
    
    .status-attention {
        color: #f59e0b;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        font-size: 0.875rem;
    }
    
    .status-critical {
        color: #ef4444;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        font-size: 0.875rem;
    }
    
    /* Metric Display */
    .metric-value {
        font-size: 2.5rem;
        font-weight: 700;
        letter-spacing: -0.03em;
        line-height: 1;
        margin: 8px 0;
    }
    
    .metric-label {
        font-size: 0.875rem;
        color: #94a3b8;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        font-weight: 600;
    }
    
    .metric-subtitle {
        font-size: 0.75rem;
        color: #64748b;
        margin-top: 4px;
    }
    
    /* Problem Solution Cards */
    .problem-solved {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.08) 0%, rgba(5, 150, 105, 0.08) 100%);
        border-left: 4px solid #10b981;
        padding: 20px 24px;
        border-radius: 12px;
        margin: 16px 0;
    }
    
    .problem-title {
        font-size: 16px;
        font-weight: 700;
        color: #10b981;
        margin-bottom: 12px;
        letter-spacing: -0.01em;
    }
    
    .problem-text {
        font-size: 14px;
        line-height: 1.7;
        color: #cbd5e1;
        margin: 8px 0;
    }
    
    .problem-label {
        font-weight: 600;
        color: #f1f5f9;
        text-transform: uppercase;
        font-size: 11px;
        letter-spacing: 0.1em;
        margin-right: 8px;
    }
    
    /* Buttons */
    .stButton button {
        background: linear-gradient(135deg, rgba(0, 242, 254, 0.1) 0%, rgba(79, 172, 254, 0.1) 100%);
        border: 1px solid rgba(0, 242, 254, 0.2);
        border-radius: 8px;
        color: #00f2fe;
        font-weight: 600;
        padding: 10px 20px;
        transition: all 0.3s ease;
    }
    
    .stButton button:hover {
        background: linear-gradient(135deg, rgba(0, 242, 254, 0.2) 0%, rgba(79, 172, 254, 0.2) 100%);
        border-color: rgba(0, 242, 254, 0.4);
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0, 242, 254, 0.2);
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: rgba(15, 23, 42, 0.5);
        padding: 8px;
        border-radius: 12px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 12px 24px;
        font-weight: 600;
        color: #94a3b8;
        background: transparent;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, rgba(0, 242, 254, 0.15) 0%, rgba(79, 172, 254, 0.15) 100%);
        color: #00f2fe;
    }
    
    /* Chat Messages */
    .stChatMessage {
        background: rgba(30, 41, 59, 0.6);
        border: 1px solid rgba(148, 163, 184, 0.1);
        border-radius: 12px;
        padding: 16px;
        margin: 8px 0;
    }
    
    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, rgba(15, 23, 42, 0.95) 0%, rgba(30, 41, 59, 0.95) 100%);
        border-right: 1px solid rgba(148, 163, 184, 0.1);
    }
    
    section[data-testid="stSidebar"] .element-container {
        color: #cbd5e1;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #f1f5f9;
        letter-spacing: -0.02em;
    }
    
    /* Input Fields */
    .stTextInput input, .stSelectbox select {
        background: rgba(30, 41, 59, 0.5);
        border: 1px solid rgba(148, 163, 184, 0.2);
        border-radius: 8px;
        color: #f1f5f9;
    }
    
    .stTextInput input:focus, .stSelectbox select:focus {
        border-color: rgba(0, 242, 254, 0.5);
        box-shadow: 0 0 0 2px rgba(0, 242, 254, 0.1);
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(30, 41, 59, 0.6);
        border-radius: 8px;
        color: #cbd5e1;
        font-weight: 600;
    }
    
    /* Remove default padding */
    .block-container {
        padding-top: 2rem;
    }
    
    /* Professional header */
    .app-header {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.95) 0%, rgba(15, 23, 42, 0.95) 100%);
        padding: 32px;
        border-radius: 16px;
        margin-bottom: 32px;
        border: 1px solid rgba(148, 163, 184, 0.1);
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
    }
    
    .app-title {
        font-size: 2.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -0.03em;
        margin: 0;
        line-height: 1.2;
    }
    
    .app-subtitle {
        font-size: 1.125rem;
        color: #94a3b8;
        margin-top: 8px;
        font-weight: 400;
        letter-spacing: 0.01em;
    }
</style>
""", unsafe_allow_html=True)


# Initialize Session State Objects
if "mas_system" not in st.session_state:
    st.session_state.mas_system = MultiAgentSystem()
if "history" not in st.session_state:
    st.session_state.history = []
if "agent_logs" not in st.session_state:
    st.session_state.agent_logs = []
if "crew_output" not in st.session_state:
    st.session_state.crew_output = None


mas = st.session_state.mas_system


# Top Header Banner
col_title, col_health, col_safety = st.columns([3, 1.2, 1.2])

with col_title:
    st.title("LUMEN AGENTOPS")
    st.caption("Multi-Agent Autonomous Process Control System for Offset UV Printing")

# Step simulator once for fresh telemetry and avatars
telemetry, new_logs, avatars = mas.step(dt=1.0)
st.session_state.agent_logs.extend(new_logs)

# Keep history window capped at 50 frames
hist_frame = telemetry.to_dict()
st.session_state.history.append(hist_frame)
if len(st.session_state.history) > 50:
    st.session_state.history.pop(0)

df_hist = pd.DataFrame(st.session_state.history)


with col_health:
    st.metric(
        label="SYSTEM HEALTH",
        value=f"{telemetry.system_health_pct:.1f}%",
        delta=f"{telemetry.system_health_pct - 100.0:.1f}%" if telemetry.system_health_pct < 100 else "OPTIMAL"
    )

with col_safety:
    safety_color = "status-optimal" if telemetry.safety_state == SystemSafetyState.OPTIMAL else ("status-attention" if telemetry.safety_state == SystemSafetyState.ATTENTION else "status-critical")
    st.markdown(f"**SAFETY STATE**")
    st.markdown(f"<h3 class='{safety_color}'>{telemetry.safety_state.value}</h3>", unsafe_allow_html=True)


# Sidebar Controls & Agent Tuning
st.sidebar.header("Press Control & Substrates")

auto_refresh = st.sidebar.toggle("Live Telemetry Stream", value=True, help="Toggle OFF to use the Chat / Iframe tabs stably without page reloads.")

# Substrate Profile Selector
from simulator.config import SUBSTRATE_PROFILES
selected_sub_key = st.sidebar.selectbox(
    "Substrate Stock Profile",
    options=list(SUBSTRATE_PROFILES.keys()),
    format_func=lambda k: SUBSTRATE_PROFILES[k]["name"]
)

if mas.simulator.current_substrate != selected_sub_key:
    mas.simulator.set_substrate_profile(selected_sub_key)
    st.toast(f"Applied substrate profile: {SUBSTRATE_PROFILES[selected_sub_key]['name']}", icon="📄")

# Press Speed Slider
new_speed = st.sidebar.slider(
    "Press Speed (SPH)",
    min_value=4000,
    max_value=16000,
    value=int(telemetry.press_speed_sph),
    step=500
)
mas.simulator.press_speed_sph = float(new_speed)

st.sidebar.markdown("---")
st.sidebar.subheader("AI Specialist Systems")

# Enhanced Agents Info
with st.sidebar.expander("Enhanced Specialists (8 Agents)", expanded=False):
    from simulator.enhanced_agents import ENHANCED_AGENT_PERSONAS
    
    st.markdown("""
    **Enterprise Solutions:**
    
    **PowerGuard** - Power regulation & optimization  
    **UVShield** - Safety & exposure control  
    **LampSense** - Efficiency monitoring & analytics  
    **ChemBalance** - Automated chemistry control  
    **SubstrateAdvisor** - Material compatibility  
    **CostWise** - Investment & ROI analysis  
    **ToxSafe** - Chemical safety compliance  
    **AutoMaster** - Process automation design
    """)
    
    st.info("Access via AI Agent Console tab")

# Original Agents Info
with st.sidebar.expander("Standard Control Agents (5 Agents)", expanded=False):
    st.markdown("""
    **Core Functions:**
    
    **Volt** - Power & Energy Management  
    **Alchemist** - Chemistry Control  
    **Aegis** - Safety & Environmental  
    **Argus** - Quality Inspection  
    **Maestro** - Operations Supervisor
    """)

st.sidebar.markdown("---")
st.sidebar.subheader("System Configuration")

# Volt Agent Controls
with st.sidebar.expander("[PWR] Volt (Power Optimizer)", expanded=False):
    mas.config.target_uv_intensity = st.slider("Target UV Intensity (mW/cm²)", 280.0, 450.0, float(mas.config.target_uv_intensity), 10.0)
    mas.config.eco_mode = st.selectbox("Energy Execution Mode", ["ECO_SAVER", "BALANCED", "MAX_PERFORMANCE"], index=1)
    mas.config.max_power_limit_kw = st.slider("Max Power Limit (kW)", 15.0, 25.0, float(mas.config.max_power_limit_kw), 1.0)

# Alchemist Agent Controls
with st.sidebar.expander("[CHM] Alchemist (Fluid Chemist)", expanded=False):
    mas.config.target_ph_setpoint = st.slider("Target pH Setpoint", 4.80, 5.50, float(mas.config.target_ph_setpoint), 0.05)
    mas.config.dosing_sensitivity = st.slider("Dosing Sensitivity Gain", 0.5, 2.0, float(mas.config.dosing_sensitivity), 0.1)
    mas.config.max_conductivity_limit = st.slider("Max Conductivity Limit (µS/cm)", 1800.0, 2600.0, float(mas.config.max_conductivity_limit), 50.0)

# Aegis Agent Controls
with st.sidebar.expander("[SFT] Aegis (Environmental Safety)", expanded=False):
    mas.config.max_roller_temp_limit_c = st.slider("Max Roller Temp Limit (°C)", 22.0, 30.0, float(mas.config.max_roller_temp_limit_c), 0.5)
    mas.config.chiller_gain = st.slider("Chiller Cooling Gain", 0.5, 2.0, float(mas.config.chiller_gain), 0.1)

# Argus Agent Controls
with st.sidebar.expander("[QUA] Argus (Vision Quality)", expanded=False):
    mas.config.defect_sensitivity_pct = st.slider("Defect Sensitivity (%)", 70.0, 99.0, float(mas.config.defect_sensitivity_pct), 1.0)
    mas.config.auto_halt_on_defect = st.checkbox("Auto-Halt Press on Critical Defect", value=mas.config.auto_halt_on_defect)

# Maestro Agent Controls
with st.sidebar.expander("[SUP] Maestro (Master Supervisor)", expanded=False):
    mas.config.orchestration_mode = st.selectbox("Orchestration Strategy", ["SEQUENTIAL", "PARALLEL", "HIERARCHICAL_OVERRIDE"], index=0)
    mas.config.conflict_strategy = st.selectbox("Conflict Resolution", ["SAFETY_FIRST", "QUALITY_FIRST", "THROUGHPUT_FIRST"], index=0)


st.sidebar.markdown("---")
st.sidebar.subheader("Inject Process Faults")

col_f1, col_f2 = st.sidebar.columns(2)
with col_f1:
    if st.button("[PWR] UV Power Drop"):
        mas.simulator.inject_fault(FaultType.UV_LAMP_POWER_DROP, severity=1.0, duration_sec=30.0)
        st.toast("Injected UV Power Drop fault!")
    if st.button("[CHM] pH Acid Spike"):
        mas.simulator.inject_fault(FaultType.PH_ACID_SPIKE, severity=1.5, duration_sec=30.0)
        st.toast("Injected pH Acid Spike fault!")
    if st.button("[H2O] Cond. Drift"):
        mas.simulator.inject_fault(FaultType.CONDUCTIVITY_DRIFT, severity=1.0, duration_sec=30.0)
        st.toast("Injected Conductivity Drift fault!")

with col_f2:
    if st.button("[COOL] Chiller Failure"):
        mas.simulator.inject_fault(FaultType.ROLLER_CHILLER_FAILURE, severity=1.0, duration_sec=30.0)
        st.toast("Injected Chiller Failure fault!")
    if st.button("[TEMP] Lamp Overheat"):
        mas.simulator.inject_fault(FaultType.LAMP_OVERHEAT, severity=1.0, duration_sec=30.0)
        st.toast("Injected Lamp Overheat fault!")
    if st.button("[RST] Reset Press"):
        mas.simulator.reset()
        st.session_state.history = []
        st.session_state.agent_logs = []
        st.session_state.crew_output = None
        st.toast("Simulator reset to baseline!")

st.sidebar.markdown("---")
st.sidebar.subheader("CrewAI Multi-Agent Execution")
if st.sidebar.button("Run CrewAI 5-Agent Cycle"):
    with st.spinner("Executing CrewAI 5-Agent Process Cycle under Master Supervisor..."):
        try:
            crew = build_lumen_crew(telemetry.to_dict())
            st.session_state.crew_output = str(crew.kickoff())
            st.success("CrewAI Process Cycle Completed!")
        except Exception as e:
            st.error(f"CrewAI execution error: {e}")


# Tabs Layout Navigation
tab_monitor, tab_chat, tab_iframe = st.tabs([
    "System Monitor",
    "AI Agent Console",
    "External Integration"
])


# ==========================================
# TAB 1: LIVE PRESS MONITOR & AVATARS
# ==========================================
with tab_monitor:

    # 5 AI Agentic Avatars Showcase Row
    st.markdown("### Autonomous AI Agent Avatars & Real-Time Thought Streams")
    av_cols = st.columns(5)

    for idx, av in enumerate(avatars):
        with av_cols[idx]:
            state_badge_color = "#10b981" if av.current_state == "MONITORING" else ("#f59e0b" if av.current_state in ["ANALYZING", "OPTIMIZING"] else "#ef4444")
            st.markdown(
                f"<div class='metric-card' style='border-top: 3px solid {av.color_hex};'>"
                f"<div style='display:flex; justify-content:space-between; align-items:center;'>"
                f"<span style='font-size:1.4rem;'>{av.avatar_icon} <b>{av.codename}</b></span>"
                f"<span style='background:{state_badge_color}22; color:{state_badge_color}; padding:2px 8px; border-radius:12px; font-size:0.7rem; font-weight:bold;'>{av.current_state.value}</span>"
                f"</div>"
                f"<div style='font-size:0.75rem; color:#8a9bb8; margin-top:4px;'>{av.role}</div>"
                f"<div style='font-size:0.8rem; color:#f0f4fc; background:rgba(0,0,0,0.3); padding:8px; border-radius:8px; margin-top:8px; min-height:48px; border-left:2px solid {av.color_hex};'>"
                f"<i>\"{av.thought_bubble}\"</i>"
                f"</div>"
                f"<div style='font-size:0.7rem; color:#566782; margin-top:6px; text-align:right;'>Actions: {av.actions_count}</div>"
                f"</div>",
                unsafe_allow_html=True
            )

    # Main Gauge Cards Row
    st.markdown("### 📊 Live Sensor Telemetry")
    m1, m2, m3, m4, m5, m6 = st.columns(6)

    m1.metric("UV Power", f"{telemetry.power_kw:.1f} kW", f"{telemetry.power_pct:.0f}%")
    m2.metric("UV Irradiance", f"{telemetry.uv_intensity_mw_cm2:.1f} mW/cm²", f"{telemetry.uv_lamp_temp_c:.1f}°C")
    m3.metric("Fountain pH", f"{telemetry.ph:.2f}")
    m4.metric("Conductivity", f"{telemetry.conductivity_us_cm:.0f} µS/cm")
    m5.metric("Roller Temp", f"{telemetry.roller_temp_c:.1f} °C")
    m6.metric("Press Speed", f"{int(telemetry.press_speed_sph):,} SPH")

    # Real-Time Telemetry Sparkline Charts & Vision Panel
    col_charts, col_logs = st.columns([7, 5])

    with col_charts:
        st.subheader("📈 Curing & Dampening Chemistry Dynamics")

        fig_uv = make_subplots(specs=[[{"secondary_y": True}]])
        fig_uv.add_trace(go.Scatter(y=df_hist["uv_intensity_mw_cm2"], name="UV Intensity (mW/cm²)", line=dict(color="#00f2fe", width=2)), secondary_y=False)
        fig_uv.add_trace(go.Scatter(y=df_hist["power_kw"], name="Power (kW)", line=dict(color="#ffb703", width=1.5, dash="dash")), secondary_y=True)
        fig_uv.update_layout(height=230, margin=dict(l=10, r=10, t=25, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color="#8a9bb8"))
        st.plotly_chart(fig_uv, use_container_width=True)

        fig_chem = make_subplots(specs=[[{"secondary_y": True}]])
        fig_chem.add_trace(go.Scatter(y=df_hist["ph"], name="pH Level", line=dict(color="#ff007f", width=2)), secondary_y=False)
        fig_chem.add_trace(go.Scatter(y=df_hist["conductivity_us_cm"], name="Conductivity (µS/cm)", line=dict(color="#ffb703", width=1.5)), secondary_y=True)
        fig_chem.update_layout(height=230, margin=dict(l=10, r=10, t=25, b=10), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", font=dict(color="#8a9bb8"))
        st.plotly_chart(fig_chem, use_container_width=True)

    with col_logs:
        st.subheader("Vision Inspection & Autonomous Agent Log")

        defect_color = "status-optimal" if telemetry.defect_status == DefectStatus.NORMAL else "status-critical"
        st.markdown(f"**Defect Classification:** <span class='{defect_color}'>{telemetry.defect_status.value}</span> (Confidence: {telemetry.defect_confidence * 100:.0f}%)", unsafe_allow_html=True)
        st.markdown(f"**Active Fault Trigger:** `{telemetry.active_fault.value}`")

        st.markdown("#### Real-time Agent Interventions")
        log_container = st.container(height=350)
        with log_container:
            if st.session_state.agent_logs:
                for log in reversed(st.session_state.agent_logs[-30:]):
                    log_time = time.strftime('%H:%M:%S', time.localtime(log['timestamp']))
                    st.markdown(
                        f"<div class='agent-log'>"
                        f"<b style='color:#00f2fe;'>[{log_time}] [{log['agent']}]</b><br/>"
                        f"<span style='color:#ffb703;'>Action: {log['action']} -> {log['target']}</span><br/>"
                        f"<span style='color:#8a9bb8;'>{log['reason']}</span>"
                        f"</div>",
                        unsafe_allow_html=True
                    )
            else:
                st.info("No active fault interventions. All multi-agent process control loops nominal.")

    # Visual Interactive Workflow Node Pipeline Diagram
    st.markdown("### Multi-Agent Automation Workflow")
    st.markdown(
        """
        <div style="background: rgba(18, 24, 38, 0.75); padding: 18px; border-radius: 12px; border: 1px solid rgba(255, 255, 255, 0.08); text-align: center;">
          <svg width="100%" height="100" viewBox="0 0 1000 100">
            <path d="M 120 50 L 260 20 L 460 20 L 660 50 L 860 50" stroke="#00f2fe" stroke-width="2" fill="none" stroke-dasharray="6,6" />
            <path d="M 120 50 L 260 50 L 460 50 L 660 50 L 860 50" stroke="#10b981" stroke-width="2" fill="none" stroke-dasharray="6,6" />
            <path d="M 120 50 L 260 80 L 460 80 L 660 50 L 860 50" stroke="#ff007f" stroke-width="2" fill="none" stroke-dasharray="6,6" />
            
            <rect x="20" y="25" width="100" height="50" rx="8" fill="#121826" stroke="#00f2fe" stroke-width="2"/>
            <text x="70" y="55" fill="#f0f4fc" font-size="12" text-anchor="middle" font-weight="bold">SENSORS</text>
            
            <rect x="260" y="5" width="120" height="30" rx="6" fill="#121826" stroke="#00f2fe" stroke-width="1.5"/>
            <text x="320" y="25" fill="#00f2fe" font-size="11" text-anchor="middle">Volt | Power</text>
            
            <rect x="260" y="38" width="120" height="30" rx="6" fill="#121826" stroke="#10b981" stroke-width="1.5"/>
            <text x="320" y="58" fill="#10b981" font-size="11" text-anchor="middle">Aegis | Safety</text>
            
            <rect x="260" y="70" width="120" height="25" rx="6" fill="#121826" stroke="#ff007f" stroke-width="1.5"/>
            <text x="320" y="87" fill="#ff007f" font-size="10" text-anchor="middle">Alchemist | pH</text>
            
            <rect x="580" y="25" width="150" height="50" rx="8" fill="#121826" stroke="#f59e0b" stroke-width="2"/>
            <text x="655" y="55" fill="#f59e0b" font-size="12" text-anchor="middle" font-weight="bold">MAESTRO</text>
            
            <rect x="850" y="25" width="120" height="50" rx="8" fill="#121826" stroke="#10b981" stroke-width="2"/>
            <text x="910" y="55" fill="#10b981" font-size="12" text-anchor="middle" font-weight="bold">ACTUATOR</text>
          </svg>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.session_state.crew_output:
        st.markdown("---")
        st.subheader("CrewAI Master Supervisor Directive")
        st.info(st.session_state.crew_output)


# ==========================================
# TAB 2: INTERACTIVE AI AGENT CHAT
# ==========================================
with tab_chat:
    st.subheader("💬 Interactive Multi-Agent Chat Console")
    st.caption("Converse with individual agents or trigger the full Dify-style parallel-merge orchestration workflow.")

    from simulator.agent_chat import generate_agent_response, run_parallel_agent_workflow, AGENT_PERSONAS
    from simulator.enhanced_agents import ENHANCED_AGENT_PERSONAS, generate_enhanced_agent_response

    if "chat_messages" not in st.session_state:
        st.session_state.chat_messages = []

    # Professional Mode Selection
    st.markdown("""
    <div class="app-header">
        <h1 class="app-title">AI Agent Console</h1>
        <p class="app-subtitle">Enterprise-Grade Multi-Agent Orchestration System</p>
    </div>
    """, unsafe_allow_html=True)

    col_mode, col_agent = st.columns([1, 2])
    
    with col_mode:
        chat_mode = st.selectbox(
            "Orchestration Mode",
            ["Enhanced Specialists", "Standard Agents", "Parallel Workflow"],
            label_visibility="visible"
        )

    with col_agent:
        if "Enhanced" in chat_mode:
            agent_options = list(ENHANCED_AGENT_PERSONAS.keys())
            
            # Create professional agent labels
            agent_labels = {
                "power_regulator": "PowerGuard | Power Supply Regulation",
                "safety_guard": "UVShield | Safety & Exposure Control",
                "lamp_monitor": "LampSense | Lamp Efficiency Monitoring",
                "chemistry_controller": "ChemBalance | Water Chemistry Automation",
                "substrate_expert": "SubstrateAdvisor | Material Compatibility",
                "cost_optimizer": "CostWise | Investment & ROI Analysis",
                "toxicity_analyst": "ToxSafe | Chemical Safety Monitoring",
                "automation_engineer": "AutoMaster | Process Automation"
            }
            
            selected_agent = st.selectbox(
                "Select AI Specialist",
                options=agent_options,
                format_func=lambda k: agent_labels.get(k, k)
            )
        elif "Standard" in chat_mode:
            agent_labels_std = {
                "volt": "Volt | Power & Energy Optimization",
                "aegis": "Aegis | Environmental Safety Control",
                "alchemist": "Alchemist | Dampening Fluid Chemistry",
                "argus": "Argus | Vision Quality Inspection",
                "maestro": "Maestro | Master Operations Supervisor"
            }
            
            selected_agent = st.selectbox(
                "Select AI Agent",
                options=["volt", "aegis", "alchemist", "argus", "maestro"],
                format_func=lambda k: agent_labels_std.get(k, k)
            )
        else:
            st.info("Multi-Agent Orchestration: All specialists will collaborate on complex queries")

    # Professional Quick Actions
    st.markdown("##### Quick Actions")
    action_cols = st.columns(4)
    
    if "Enhanced" in chat_mode:
        with action_cols[0]:
            if st.button("Power Analysis", use_container_width=True):
                st.session_state.pending_prompt = "Analyze current power consumption and recommend optimization strategies"
        with action_cols[1]:
            if st.button("Safety Audit", use_container_width=True):
                st.session_state.pending_prompt = "Perform comprehensive UV safety audit and exposure control assessment"
        with action_cols[2]:
            if st.button("Chemistry Status", use_container_width=True):
                st.session_state.pending_prompt = "Report on pH and conductivity status with automation recommendations"
        with action_cols[3]:
            if st.button("ROI Report", use_container_width=True):
                st.session_state.pending_prompt = "Generate investment return analysis and cost reduction opportunities"
    else:
        with action_cols[0]:
            if st.button("System Health", use_container_width=True):
                st.session_state.pending_prompt = "Provide comprehensive system health assessment"
        with action_cols[1]:
            if st.button("Energy Status", use_container_width=True):
                st.session_state.pending_prompt = "Analyze current energy consumption and UV curing efficiency"
        with action_cols[2]:
            if st.button("Chemical Balance", use_container_width=True):
                st.session_state.pending_prompt = "Review dampening solution chemistry and balance"
        with action_cols[3]:
            if st.button("Quality Check", use_container_width=True):
                st.session_state.pending_prompt = "Inspect print quality and defect status"

    st.markdown("---")

    # Display Chat History
    chat_box = st.container(height=450)
    with chat_box:
        for msg in st.session_state.chat_messages:
            with st.chat_message(msg["role"], avatar=msg.get("avatar", None)):
                st.write(msg["content"])
                if "workflow" in msg:
                    st.caption(f"Workflow: {' → '.join(msg['workflow'])}")
                if "agent_info" in msg:
                    st.caption(f"Specialist Focus: {msg['agent_info']}")

    # Handle Chat Input
    prompt = st.chat_input("Enter your query for the AI specialist...")
    if "pending_prompt" in st.session_state and st.session_state.pending_prompt:
        prompt = st.session_state.pending_prompt
        st.session_state.pending_prompt = None

    if prompt:
        # Add user message
        st.session_state.chat_messages.append({"role": "user", "content": prompt})
        
        if "Enhanced" in chat_mode:
            # Use Enhanced Agents
            persona = ENHANCED_AGENT_PERSONAS[selected_agent]
            with st.spinner(f"Processing with {persona['name']}..."):
                resp_text = generate_enhanced_agent_response(selected_agent, prompt, telemetry.to_dict())
                st.session_state.chat_messages.append({
                    "role": "assistant", 
                    "content": resp_text,
                    "agent_info": persona["real_world_focus"]
                })
        
        elif "Standard" in chat_mode:
            # Use Original Agents
            with st.spinner("Analyzing..."):
                resp_text = generate_agent_response(selected_agent, prompt, telemetry.to_dict())
                st.session_state.chat_messages.append({"role": "assistant", "content": resp_text})
        
        else:
            # Execute the parallel workflow
            with st.spinner("Orchestrating parallel agent tasks..."):
                res = run_parallel_agent_workflow(prompt, telemetry.to_dict())
                st.session_state.chat_messages.append({
                    "role": "assistant",
                    "content": res["decision"],
                    "avatar": "👑",
                    "workflow": res["workflow_path"]
                })
        st.rerun()


# ==========================================
# TAB 3: EXTERNAL INTEGRATION
# ==========================================
with tab_iframe:
    st.subheader("External Integration")
    st.caption("Third-party chatbot integration interface")
    
    st.markdown(
        """
        <iframe
         src="https://udify.app/chatbot/2ybGqQK52MyH6woK"
         style="width: 100%; height: 100%; min-height: 700px"
         frameborder="0"
         allow="microphone">
        </iframe>
        """,
        unsafe_allow_html=True
    )


# Auto-refresh loop trigger
if auto_refresh:
    time.sleep(1.0)
    st.rerun()


