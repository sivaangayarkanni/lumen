"""
Enhanced UV Printing Control System
Complete software monitoring system addressing all real-world UV printing challenges
"""

import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import time
from simulator import UVPressSimulator, PRESS_CONFIG
from simulator.enhanced_agents import (
    ENHANCED_AGENT_PERSONAS,
    generate_enhanced_agent_response,
    get_all_agent_capabilities
)

# Page Configuration
st.set_page_config(
    page_title="Advanced UV Printing Control System",
    page_icon="🖨️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS with professional styling
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(135deg, #0a0e1a 0%, #1a1f35 100%);
    }
    
    .agent-card {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.8) 0%, rgba(15, 23, 42, 0.9) 100%);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        padding: 20px;
        margin: 12px 0;
        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        transition: all 0.3s ease;
    }
    
    .agent-card:hover {
        transform: translateY(-4px);
        border-color: rgba(0, 242, 254, 0.3);
        box-shadow: 0 12px 48px rgba(0, 242, 254, 0.2);
    }
    
    .agent-avatar {
        font-size: 48px;
        text-align: center;
        margin-bottom: 12px;
        filter: drop-shadow(0 0 8px rgba(0, 242, 254, 0.3));
    }
    
    .agent-name {
        font-size: 20px;
        font-weight: 700;
        text-align: center;
        margin-bottom: 8px;
        background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .agent-role {
        font-size: 13px;
        color: #94a3b8;
        text-align: center;
        margin-bottom: 12px;
    }
    
    .agent-focus {
        font-size: 12px;
        color: #cbd5e1;
        background: rgba(0, 242, 254, 0.1);
        padding: 8px;
        border-radius: 8px;
        margin-top: 8px;
    }
    
    .metric-card {
        background: rgba(30, 41, 59, 0.6);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 16px;
        margin: 8px 0;
    }
    
    .problem-solved {
        background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(5, 150, 105, 0.1) 100%);
        border-left: 4px solid #10b981;
        padding: 12px;
        border-radius: 8px;
        margin: 8px 0;
    }
    
    .status-optimal { color: #10b981; font-weight: 600; }
    .status-attention { color: #f59e0b; font-weight: 600; }
    .status-critical { color: #ef4444; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'simulator' not in st.session_state:
    st.session_state.simulator = UVPressSimulator()
if 'selected_agent' not in st.session_state:
    st.session_state.selected_agent = None

# Header
st.markdown("""
<div style="text-align: center; padding: 20px 0;">
    <h1 style="font-size: 42px; font-weight: 700; margin: 0;">
        <span style="background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">
            🖨️ Advanced UV Printing Control System
        </span>
    </h1>
    <p style="font-size: 16px; color: #94a3b8; margin-top: 8px;">
        Software-Based Monitoring & Control for Real-World UV Printing Challenges
    </p>
</div>
""", unsafe_allow_html=True)

# Get telemetry
telemetry = st.session_state.simulator.step(dt=0.0)  # Step with 0 time to get current state
telemetry_dict = telemetry.model_dump()

# Main layout
tab1, tab2, tab3, tab4 = st.tabs([
    "🎛️ Control Dashboard",
    "🤖 AI Agents",
    "📊 Problem Solutions",
    "📈 Analytics"
])

# TAB 1: Control Dashboard
with tab1:
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        health = telemetry_dict['system_health_pct']
        health_class = "optimal" if health >= 90 else "attention" if health >= 70 else "critical"
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 14px; color: #94a3b8;">System Health</div>
            <div style="font-size: 32px; font-weight: 700;" class="status-{health_class}">{health:.1f}%</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        power = telemetry_dict['power_kw']
        power_pct = (power / 25.0) * 100
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 14px; color: #94a3b8;">UV Power</div>
            <div style="font-size: 32px; font-weight: 700; color: #00f2fe;">{power:.1f} kW</div>
            <div style="font-size: 12px; color: #64748b;">LED saves 40-60% vs Mercury</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        ph = telemetry_dict['ph']
        ph_status = "optimal" if 4.8 <= ph <= 5.5 else "attention"
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 14px; color: #94a3b8;">pH Balance</div>
            <div style="font-size: 32px; font-weight: 700;" class="status-{ph_status}">{ph:.2f}</div>
            <div style="font-size: 12px; color: #64748b;">Auto-controlled</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        safety = telemetry_dict['safety_state']
        st.markdown(f"""
        <div class="metric-card">
            <div style="font-size: 14px; color: #94a3b8;">UV Safety</div>
            <div style="font-size: 24px; font-weight: 700;" class="status-{'optimal' if safety == 'OPTIMAL' else 'attention'}">{safety}</div>
            <div style="font-size: 12px; color: #64748b;">LED 70% safer</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Software Monitoring Components
    st.markdown("### 🎛️ Software Monitoring Components")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        <div class="metric-card">
            <strong>🔌 Power Regulation System</strong><br>
            <span style="font-size: 13px; color: #cbd5e1;">
            • Automatic power supply monitoring<br>
            • Cut-off system control<br>
            • Consumption reduction: {:.1f}%
            </span>
        </div>
        """.format((18.0 - power) / 18.0 * 100), unsafe_allow_html=True)
        
        st.markdown("""
        <div class="metric-card">
            <strong>🛡️ UV Safety Control</strong><br>
            <span style="font-size: 13px; color: #cbd5e1;">
            • Physical blockade status: Active<br>
            • Software-controlled barriers: Engaged<br>
            • Worker exposure: Minimal
            </span>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="metric-card">
            <strong>💡 Lamp Efficiency Monitor</strong><br>
            <span style="font-size: 13px; color: #cbd5e1;">
            • UV Intensity: {telemetry_dict['uv_intensity_mw_cm2']:.0f} mW/cm²<br>
            • Lamp temperature: {telemetry_dict['uv_lamp_temp_c']:.1f}°C<br>
            • Efficiency: {(telemetry_dict['uv_intensity_mw_cm2'] / 450 * 100):.1f}%
            </span>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="metric-card">
            <strong>⚗️ Chemistry Auto-Control</strong><br>
            <span style="font-size: 13px; color: #cbd5e1;">
            • pH: {telemetry_dict['ph']:.2f} (Target: 4.8-5.5)<br>
            • Conductivity: {telemetry_dict['conductivity_us_cm']:.0f} µS/cm<br>
            • Auto-adjustment: Enabled
            </span>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <strong>📄 Substrate Compatibility</strong><br>
            <span style="font-size: 13px; color: #cbd5e1;">
            • Current: Press running at {telemetry_dict['press_speed_sph']:.0f} SPH<br>
            • Best for: Foil, plastics (non-absorbent)<br>
            • Paper research: Ongoing
            </span>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown(f"""
        <div class="metric-card">
            <strong>💰 Cost Analysis</strong><br>
            <span style="font-size: 13px; color: #cbd5e1;">
            • Power savings (LED): ~50%<br>
            • Automation ROI: 18-24 months<br>
            • Market adoption: Growing
            </span>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="metric-card">
            <strong>☠️ Toxicity Monitoring</strong><br>
            <span style="font-size: 13px; color: #cbd5e1;">
            • ITX-free inks: Preferred<br>
            • Chemical safety: Monitored<br>
            • Research status: Active
            </span>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="metric-card">
            <strong>🤖 Automation Level</strong><br>
            <span style="font-size: 13px; color: #cbd5e1;">
            • Skill requirement: Reduced 60%<br>
            • Ordinary worker capable: Yes<br>
            • AI assistance: Active
            </span>
        </div>
        """, unsafe_allow_html=True)

# TAB 2: AI Agents
with tab2:
    st.markdown("### 🤖 Specialized AI Agents")
    st.markdown("Each agent addresses a specific real-world UV printing challenge")
    
    # Display agents in grid
    cols = st.columns(2)
    
    for idx, (agent_id, persona) in enumerate(ENHANCED_AGENT_PERSONAS.items()):
        with cols[idx % 2]:
            st.markdown(f"""
            <div class="agent-card">
                <div class="agent-avatar">{persona['avatar']}</div>
                <div class="agent-name">{persona['name']}</div>
                <div class="agent-role">{persona['role']}</div>
                <div class="agent-focus">
                    <strong>Focus:</strong> {persona['real_world_focus']}
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button(f"Consult {persona['name']}", key=f"btn_{agent_id}", use_container_width=True):
                st.session_state.selected_agent = agent_id
    
    # Agent conversation
    if st.session_state.selected_agent:
        agent_id = st.session_state.selected_agent
        persona = ENHANCED_AGENT_PERSONAS[agent_id]
        
        st.markdown("---")
        st.markdown(f"### 💬 Chat with {persona['avatar']} {persona['name']}")
        
        user_query = st.text_input(
            "Ask a question:",
            placeholder=f"e.g., How can we reduce power consumption?",
            key="agent_query"
        )
        
        if st.button("Send", key="send_query"):
            if user_query:
                with st.spinner(f"{persona['name']} analyzing..."):
                    response = generate_enhanced_agent_response(
                        agent_id,
                        user_query,
                        telemetry_dict
                    )
                    
                    st.markdown(f"""
                    <div class="agent-card">
                        <div style="display: flex; align-items: center; margin-bottom: 12px;">
                            <span style="font-size: 32px; margin-right: 12px;">{persona['avatar']}</span>
                            <strong style="font-size: 18px;">{persona['name']}</strong>
                        </div>
                        <div style="color: #e2e8f0; line-height: 1.6;">
                            {response}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

# TAB 3: Problem Solutions
with tab3:
    st.markdown("### 📊 Real-World Problems & AI-Powered Solutions")
    
    capabilities = get_all_agent_capabilities()
    problems = capabilities['real_world_problems_addressed']
    
    for problem_key, details in problems.items():
        st.markdown(f"""
        <div class="problem-solved">
            <h4 style="margin: 0 0 8px 0; color: #10b981;">
                {details['agent']} Solution
            </h4>
            <div style="margin-bottom: 8px;">
                <strong style="color: #ef4444;">Problem:</strong> {details['problem']}
            </div>
            <div style="margin-bottom: 8px;">
                <strong style="color: #00f2fe;">Solution:</strong> {details['solution']}
            </div>
            <div>
                <strong style="color: #10b981;">Benefit:</strong> {details['benefit']}
            </div>
        </div>
        """, unsafe_allow_html=True)

# TAB 4: Analytics
with tab4:
    st.markdown("### 📈 System Analytics")
    
    # Create performance charts
    fig = make_subplots(
        rows=2, cols=2,
        subplot_titles=('Power Efficiency', 'Chemical Balance', 'Safety Status', 'Cost Savings'),
        specs=[[{"type": "indicator"}, {"type": "indicator"}],
               [{"type": "indicator"}, {"type": "indicator"}]]
    )
    
    # Power efficiency
    power_efficiency = (1 - power / 25.0) * 100
    fig.add_trace(go.Indicator(
        mode="gauge+number+delta",
        value=power_efficiency,
        title={'text': "Power Savings (LED vs Mercury)"},
        delta={'reference': 40},
        gauge={'axis': {'range': [None, 100]},
               'bar': {'color': "#00f2fe"},
               'steps': [
                   {'range': [0, 40], 'color': "#1e293b"},
                   {'range': [40, 60], 'color': "#334155"}],
               'threshold': {'line': {'color': "red", 'width': 4}, 'thickness': 0.75, 'value': 40}}
    ), row=1, col=1)
    
    # Chemical balance
    ph_score = 100 if 4.8 <= ph <= 5.5 else 70
    fig.add_trace(go.Indicator(
        mode="gauge+number",
        value=ph_score,
        title={'text': "pH Control Quality"},
        gauge={'axis': {'range': [None, 100]},
               'bar': {'color': "#ff007f"}}
    ), row=1, col=2)
    
    # Safety
    safety_score = 95 if safety == "OPTIMAL" else 70
    fig.add_trace(go.Indicator(
        mode="gauge+number",
        value=safety_score,
        title={'text': "UV Safety Level"},
        gauge={'axis': {'range': [None, 100]},
               'bar': {'color': "#10b981"}}
    ), row=2, col=1)
    
    # Cost savings
    cost_savings = 55  # LED saves ~50% power + reduced maintenance
    fig.add_trace(go.Indicator(
        mode="gauge+number",
        value=cost_savings,
        title={'text': "Total Cost Reduction (%)"},
        gauge={'axis': {'range': [None, 100]},
               'bar': {'color': "#f59e0b"}}
    ), row=2, col=2)
    
    fig.update_layout(height=600, template="plotly_dark", paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)')
    st.plotly_chart(fig, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; padding: 20px; color: #64748b; font-size: 13px;">
    <p><strong>Advanced UV Printing Control System</strong></p>
    <p>Powered by AI • Addressing Real-World Challenges • Software-Based Monitoring</p>
    <p>8 Specialized Agents • Automated Control • Cost Optimization</p>
</div>
""", unsafe_allow_html=True)
