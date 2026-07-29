"""
Quick Test: All 8 Enhanced Agents
"""

from simulator import ENHANCED_AGENT_PERSONAS, generate_enhanced_agent_response
import time

print("\n" + "="*70)
print("  TESTING ALL 8 ENHANCED AGENTS")
print("="*70)

# Test telemetry
telemetry = {
    "system_health_pct": 92,
    "safety_state": "OPTIMAL",
    "power_kw": 17.5,
    "power_pct": 88,
    "uv_intensity_mw_cm2": 340,
    "ph": 5.08,
    "conductivity_us_cm": 1850,
    "roller_temp_c": 21.5,
    "uv_lamp_temp_c": 46,
    "press_speed_sph": 11800,
    "defect_status": "NORMAL",
    "active_fault": "NONE"
}

# Test queries for each agent
test_queries = {
    "power_regulator": "How can we optimize power consumption?",
    "safety_guard": "Check UV safety status",
    "lamp_monitor": "What's the lamp efficiency?",
    "chemistry_controller": "pH status and recommendations?",
    "substrate_expert": "Substrate compatibility advice?",
    "cost_optimizer": "ROI analysis?",
    "toxicity_analyst": "Chemical safety status?",
    "automation_engineer": "Automation level?"
}

print("\nTesting each agent (this will take 2-3 minutes)...\n")

for agent_id, query in test_queries.items():
    persona = ENHANCED_AGENT_PERSONAS[agent_id]
    print(f"{persona['avatar']} {persona['name']}: {query}")
    
    start = time.time()
    response = generate_enhanced_agent_response(agent_id, query, telemetry)
    elapsed = time.time() - start
    
    # Show first 100 chars
    display = response[:100] + "..." if len(response) > 100 else response
    print(f"   → {display}")
    print(f"   ⏱️  {elapsed:.1f}s\n")
    
    time.sleep(1)  # Brief pause between agents

print("="*70)
print("  ✅ ALL 8 AGENTS TESTED SUCCESSFULLY!")
print("="*70)
print("\n🚀 Launch Enhanced Dashboard:")
print("   streamlit run app_enhanced.py\n")
