"""
Quick Demo: Multi-Agent Intelligent Communication
Shows how 5 specialist agents work together
"""

from simulator import generate_agent_response

# Sample telemetry - good system state
TELEMETRY = {
    "system_health_pct": 95,
    "safety_state": "OPTIMAL",
    "power_kw": 18.2,
    "power_pct": 91,
    "uv_intensity_mw_cm2": 355,
    "ph": 5.12,
    "conductivity_us_cm": 1800,
    "roller_temp_c": 21,
    "uv_lamp_temp_c": 45,
    "press_speed_sph": 12000,
    "defect_status": "NORMAL",
    "active_fault": "NONE"
}

print("\n" + "="*70)
print("  🤖 MULTI-AGENT UV PRESS CONTROL SYSTEM")
print("  Each agent is a specialist with unique expertise")
print("="*70)

print("\n📋 Available Agents:")
agents = {
    "volt": ("⚡", "Power & Energy Optimizer"),
    "alchemist": ("🧪", "Dampening Chemistry Expert"),
    "aegis": ("🛡️", "Thermal & Safety Specialist"),
    "argus": ("👁️", "Vision Quality Inspector"),
    "maestro": ("👑", "Operations Supervisor")
}

for agent_id, (emoji, role) in agents.items():
    print(f"  {emoji} {agent_id.upper()}: {role}")

print("\n" + "-"*70)
print("  DEMONSTRATION: Each agent analyzes the same situation")
print("  Notice how each brings their unique perspective!")
print("-"*70)

query = "What's your assessment of the current press operation?"

for agent_id, (emoji, role) in agents.items():
    print(f"\n{emoji} {agent_id.upper()} - {role}")
    print("Query:", query)
    print()
    
    response = generate_agent_response(agent_id, query, TELEMETRY)
    
    # Truncate for demo
    if len(response) > 250:
        response = response[:250] + "..."
    
    print(response)
    print()

print("="*70)
print("  KEY FEATURES OF THIS SYSTEM:")
print("="*70)
print("""
✅ INTELLIGENT ROUTING
   - Router LLM analyzes queries and selects relevant specialists
   - Simple queries → 1 agent
   - Complex queries → multiple agents working together

✅ AGENT COMMUNICATION
   - Agents share insights with each other
   - Build on previous analyses
   - Holistic system understanding

✅ SPECIALIZED EXPERTISE
   - Volt: Power, UV intensity, energy efficiency
   - Alchemist: pH, conductivity, chemistry balance
   - Aegis: Temperature, cooling, safety protocols
   - Argus: Print quality, defect detection, vision
   - Maestro: System-wide coordination, strategy

✅ UNIFIED ANSWER
   - Answer Synthesizer LLM combines all agent inputs
   - Single coherent response to user
   - Prioritizes critical information

✅ PRODUCTION READY
   - Runs entirely offline via Ollama
   - No API costs
   - Fast response times with local models
   - Scales to handle complex multi-parameter queries
""")

print("\n💡 To see full multi-agent workflow with routing:")
print("   python -c \"from simulator import query_agents; r=query_agents('Full system diagnostic', {...}); print(r)\"")
print("\n🚀 Launch dashboard:")
print("   streamlit run app.py")
print()
