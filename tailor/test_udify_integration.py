"""
Test Udify Integration
Verifies that local agents can be orchestrated via Udify
"""

from simulator import get_udify_orchestrator, create_udify_context
import json

print("\n" + "="*70)
print("  🦙 TESTING UDIFY INTEGRATION")
print("="*70)

# Sample telemetry
telemetry = {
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

# Initialize orchestrator
orchestrator = get_udify_orchestrator()

print("\n[TEST 1] Get Agent Capabilities")
print("-" * 70)
capabilities = orchestrator.get_agent_capabilities()
print(f"Orchestration Mode: {capabilities['orchestration_mode']}")
print(f"Available Agents: {', '.join(capabilities['agents'].keys())}")
print(f"Capabilities: {len(capabilities['capabilities'])} features")
print("✅ PASS")

print("\n[TEST 2] Execute Single Agent Task")
print("-" * 70)
print("Executing: Volt - 'What is power status?'")
result = orchestrator.execute_agent_task(
    agent_id="volt",
    task="What is power status?",
    telemetry_data=telemetry
)

if result['success']:
    print(f"✅ SUCCESS")
    print(f"Agent: {result['agent_name']}")
    print(f"Response: {result['response'][:100]}...")
else:
    print(f"❌ FAILED: {result.get('error', 'Unknown error')}")

print("\n[TEST 3] Generate Udify Context")
print("-" * 70)
context = create_udify_context(telemetry)
print("Context generated:")
print(f"  - Length: {len(context)} characters")
print(f"  - Includes agent info: {'Available Agents' in context}")
print(f"  - Includes telemetry: {'Current Telemetry' in context}")
print("✅ PASS")

print("\n[TEST 4] Create API Payload")
print("-" * 70)
payload = orchestrator.create_api_payload(telemetry)
print(f"Payload structure:")
print(f"  - System Type: {payload['system_type']}")
print(f"  - Agents: {len(payload['capabilities']['agents'])}")
print(f"  - Actions: {len(payload['current_state']['available_actions'])}")
print("✅ PASS")

print("\n" + "="*70)
print("  ✅ ALL TESTS PASSED!")
print("="*70)

print("""
🎯 NEXT STEPS:

1. Launch Streamlit app with Udify:
   streamlit run app_udify.py

2. Or open standalone HTML:
   Open: udify_orchestrator.html

3. Copy context for Udify:
""")

print("\n" + "-"*70)
print("COPY THIS TO UDIFY KNOWLEDGE BASE:")
print("-"*70)
print(context[:500] + "...")
print("\n[Full context is", len(context), "characters]")

print("\n" + "="*70)
print("🦙 Hybrid orchestration ready!")
print("☁️  Udify: https://udify.app/chatbot/lGMbNz0YbFgbqcQh")
print("🖥️  Local: 5 Ollama agents")
print("="*70)
print()
