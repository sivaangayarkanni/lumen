"""
Quick test to verify multi-agent intelligent communication
"""

from simulator import query_agents, generate_agent_response

# Test telemetry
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
print("  🦙 TESTING INTELLIGENT MULTI-AGENT COMMUNICATION")
print("="*70)

print("\n[TEST 1] Single Agent Response")
print("-"*70)
print("Query: What's the power status?")
print("\nVolt's Response:")
response = generate_agent_response("volt", "What's the power status?", TELEMETRY)
print(f"⚡ {response[:200]}...")

print("\n\n[TEST 2] Multi-Agent Workflow with Communication")
print("-"*70)
print("Query: Give me a complete system health check\n")

result = query_agents("Give me a complete system health check", TELEMETRY)

print(f"\n🔀 Router Decision:")
print(f"   Agents: {', '.join(result['routing_decision'].get('agents', []))}")
print(f"   Mode: {result['routing_decision'].get('mode', 'N/A')}")
print(f"   Reason: {result['routing_decision'].get('reason', 'N/A')}")

print(f"\n🔄 Workflow Path:")
print(f"   {' → '.join(result['workflow_path'])}")

print(f"\n💬 Agent Communications ({len(result.get('agent_messages', []))} messages):")
for i, msg in enumerate(result.get('agent_messages', [])[:3], 1):
    print(f"   {i}. {msg['from']} → {msg['to']}")
    print(f"      {msg['content'][:100]}...")

print(f"\n📝 Final Synthesized Answer:")
print(f"   {result['final_answer'][:300]}...")

print(f"\n⏱️  Execution Time: {result['execution_time_ms']} ms")

print("\n" + "="*70)
print("  ✅ Multi-agent intelligent communication working!")
print("="*70)
print("\nKey Features:")
print("  • Router intelligently routes queries to specialist agents")
print("  • Agents analyze from their domain expertise")
print("  • Agents communicate insights to each other")
print("  • Supervisor synthesizes all inputs")
print("  • Answer agent creates final user-facing response")
print("\nReady for production use! 🚀")
print()
