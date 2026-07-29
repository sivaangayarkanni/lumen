"""
Lumen AgentOps - Udify Orchestrator Integration
Streamlit app with embedded Udify chatbot for intelligent multi-agent orchestration
"""

import streamlit as st
import streamlit.components.v1 as components
import json
from simulator import UVPressSimulator, PRESS_CONFIG
from simulator.udify_integration import get_udify_orchestrator, create_udify_context

# Page Configuration
st.set_page_config(
    page_title="Udify Multi-Agent Orchestrator",
    page_icon="🦙",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #090c15 0%, #1a1f35 100%);
    }
    .agent-card {
        background: rgba(18, 24, 38, 0.6);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 16px;
        margin: 8px 0;
    }
    .metric-box {
        background: rgba(30, 41, 59, 0.6);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 8px;
        padding: 12px;
        margin: 4px 0;
    }
    .status-optimal { color: #10b981; font-weight: bold; }
    .status-attention { color: #f59e0b; font-weight: bold; }
    .status-critical { color: #ef4444; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'simulator' not in st.session_state:
    st.session_state.simulator = UVPressSimulator()
if 'orchestrator' not in st.session_state:
    st.session_state.orchestrator = get_udify_orchestrator()

# Header
st.markdown("""
# 🦙 Udify Multi-Agent Orchestrator
**Intelligent coordination for UV Press control system**
""")

# Sidebar
with st.sidebar:
    st.markdown("## 🎛️ System Control")
    
    # Run simulation step
    if st.button("▶️ Update Telemetry", use_container_width=True):
        st.session_state.simulator.step(dt=1.0)
        st.rerun()
    
    st.markdown("---")
    
    # Current telemetry
    telemetry = st.session_state.simulator.get_telemetry()
    telemetry_dict = telemetry.model_dump()
    
    st.markdown("## 📊 Current State")
    
    # Health status
    health = telemetry_dict['system_health_pct']
    safety = telemetry_dict['safety_state']
    
    if health >= 90:
        health_class = "status-optimal"
    elif health >= 70:
        health_class = "status-attention"
    else:
        health_class = "status-critical"
    
    st.markdown(f"""
    <div class="metric-box">
        <div style="font-size: 12px; color: #94a3b8;">System Health</div>
        <div class="metric-box"><span class="{health_class}">{health:.1f}%</span></div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(f"""
    <div class="metric-box">
        <div style="font-size: 12px; color: #94a3b8;">Safety State</div>
        <div><span class="{'status-optimal' if safety == 'OPTIMAL' else 'status-attention'}">{safety}</span></div>
    </div>
    """, unsafe_allow_html=True)
    
    # Key metrics
    st.markdown("### Key Metrics")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Power", f"{telemetry_dict['power_kw']:.1f} kW")
        st.metric("pH", f"{telemetry_dict['ph']:.2f}")
    with col2:
        st.metric("UV", f"{telemetry_dict['uv_intensity_mw_cm2']:.0f} mW/cm²")
        st.metric("Temp", f"{telemetry_dict['roller_temp_c']:.1f}°C")
    
    st.markdown("---")
    
    # Agent Status
    st.markdown("## 🤖 Agents")
    
    agents = [
        ("⚡", "Volt", "Power"),
        ("🧪", "Alchemist", "Chemistry"),
        ("🛡️", "Aegis", "Safety"),
        ("👁️", "Argus", "Quality"),
        ("👑", "Maestro", "Supervisor")
    ]
    
    for icon, name, role in agents:
        st.markdown(f"""
        <div class="agent-card">
            <span style="font-size: 20px;">{icon}</span>
            <strong>{name}</strong><br>
            <span style="font-size: 12px; color: #94a3b8;">{role}</span>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Export context
    if st.button("📋 Copy Context for Udify", use_container_width=True):
        context = create_udify_context(telemetry_dict)
        st.code(context, language="markdown")
        st.info("Copy this context and paste it into Udify's knowledge base or system prompt")

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 💬 Udify Orchestrator Chat")
    st.markdown("Ask complex questions and get coordinated responses from specialist agents")
    
    # Embed Udify chatbot
    udify_iframe = """
    <iframe 
        src="https://udify.app/chatbot/lGMbNz0YbFgbqcQh"
        style="width: 100%; height: 700px; border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 12px;"
        frameborder="0"
        allow="microphone">
    </iframe>
    """
    components.html(udify_iframe, height=720)

with col2:
    st.markdown("### 📖 How to Use")
    
    st.markdown("""
    **Simple Queries** (1 agent):
    - "What's the power status?"
    - "Check pH balance"
    - "Show temperature"
    
    **Medium Queries** (2-3 agents):
    - "Why are we getting defects?"
    - "Check power and chemistry"
    - "Analyze print quality"
    
    **Complex Queries** (all agents):
    - "Complete system diagnostic"
    - "Emergency analysis"
    - "Optimization recommendations"
    """)
    
    st.markdown("---")
    
    st.markdown("### 🎯 Example Questions")
    
    examples = [
        "What's our current system health?",
        "We're seeing smear defects, what's wrong?",
        "Analyze power efficiency",
        "Check pH and conductivity",
        "Give me a complete system report",
        "How can we optimize for metallic foil?",
        "Safety check all parameters",
        "Diagnose the active fault"
    ]
    
    for example in examples:
        if st.button(f"💡 {example}", use_container_width=True, key=example):
            st.info(f"Ask Udify: {example}")
    
    st.markdown("---")
    
    st.markdown("### ⚙️ System Info")
    
    st.markdown(f"""
    **Orchestration Mode:** Hybrid  
    **Local Agents:** 5 Ollama specialists  
    **Cloud Orchestrator:** Udify  
    **Response Time:** 15-30s per agent  
    **Status:** ✅ Online
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #64748b; font-size: 12px;">
    <p>🦙 Powered by Ollama (local agents) + Udify (cloud orchestration)</p>
    <p>UV Offset Printing Multi-Agent Control System | Version 2.0</p>
</div>
""", unsafe_allow_html=True)
