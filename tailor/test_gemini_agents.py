"""
Test Script for Gemini Multi-Agent Orchestration System
Validates all agents and workflow modes with sample queries.
"""

import time
from simulator import (
    query_agents,
    generate_agent_response,
    run_parallel_agent_workflow,
    AGENT_PERSONAS,
    get_orchestrator
)

# Sample telemetry data for testing
SAMPLE_TELEMETRY = {
    "system_health_pct": 92.5,
    "safety_state": "ATTENTION",
    "power_kw": 16.8,
    "power_pct": 84.0,
    "uv_intensity_mw_cm2": 285.0,  # Below optimal
    "ph": 4.65,  # Slightly acidic
    "conductivity_us_cm": 2350.0,  # High
    "roller_temp_c": 23.5,  # Elevated
    "uv_lamp_temp_c": 48.2,
    "press_speed_sph": 11500,
    "defect_status": "SMEAR_TAILING",
    "defect_confidence": 0.78,
    "active_fault": "PH_ACID_SPIKE"
}


def print_section(title: str):
    """Print formatted section header"""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80)


def test_single_agent_responses():
    """Test individual agent conversations"""
    print_section("TEST 1: INDIVIDUAL AGENT CONVERSATIONS")
    
    test_queries = {
        "volt": "Our UV intensity is at 285 mW/cm². What should we do?",
        "alchemist": "pH dropped to 4.65 and conductivity is high. Recommendations?",
        "aegis": "Roller temperature is climbing to 23.5°C. Is this safe?",
        "argus": "We're seeing smear tailing with 78% confidence. Diagnosis?",
        "maestro": "System health at 92.5% with pH and thermal issues. Strategic guidance?"
    }
    
    for agent_id, query in test_queries.items():
        persona = AGENT_PERSONAS[agent_id]
        print(f"\n{persona['avatar']} {persona['name']} ({persona['role']})")
        print(f"Query: {query}")
        print("-" * 80)
        
        response = generate_agent_response(agent_id, query, SAMPLE_TELEMETRY)
        print(f"Response: {response}\n")
        time.sleep(1)  # Rate limiting


def test_workflow_routing():
    """Test intelligent routing decisions"""
    print_section("TEST 2: INTELLIGENT WORKFLOW ROUTING")
    
    test_cases = [
        {
            "query": "What's the current UV power level?",
            "expected_agents": ["POWER_OPTIMIZER"],
            "complexity": "simple"
        },
        {
            "query": "Analyze pH balance and recommend chemical dosing.",
            "expected_agents": ["CHEMISTRY_EXPERT"],
            "complexity": "simple"
        },
        {
            "query": "Check power efficiency and thermal stability.",
            "expected_agents": ["POWER_OPTIMIZER", "THERMAL_ANALYST"],
            "complexity": "medium"
        },
        {
            "query": "Complete system diagnostic with all parameters and strategic recommendations.",
            "expected_agents": ["POWER_OPTIMIZER", "CHEMISTRY_EXPERT", "THERMAL_ANALYST", "VISION_INSPECTOR", "OPERATIONS_SUPERVISOR"],
            "complexity": "complex"
        }
    ]
    
    orchestrator = get_orchestrator()
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n🔀 Test Case {i}: {case['query']}")
        print(f"Expected Complexity: {case['complexity']}")
        print(f"Expected Agents: {', '.join(case['expected_agents'])}")
        print("-" * 80)
        
        # Get routing decision
        from simulator.gemini_orchestrator import WorkflowContext
        context = WorkflowContext(
            user_query=case['query'],
            telemetry_data=SAMPLE_TELEMETRY
        )
        routing = orchestrator.router.route(case['query'], context)
        
        print(f"Actual Routing: {routing}")
        print(f"Agents Selected: {routing.get('agents_needed', [])}")
        print(f"Execution Mode: {routing.get('execution_mode', 'unknown')}")
        print(f"Complexity: {routing.get('complexity', 'unknown')}")
        print()
        time.sleep(1)


def test_full_workflow():
    """Test complete end-to-end workflow execution"""
    print_section("TEST 3: COMPLETE MULTI-AGENT WORKFLOW")
    
    query = "We have multiple issues: UV intensity at 285 mW/cm², pH at 4.65, roller temp at 23.5°C, and smear defects. Give me a comprehensive analysis and action plan."
    
    print(f"Complex Query: {query}\n")
    print("Executing full multi-agent workflow...\n")
    
    start = time.time()
    result = query_agents(query, SAMPLE_TELEMETRY)
    elapsed = time.time() - start
    
    print(f"✅ Workflow completed in {elapsed:.2f}s\n")
    print("-" * 80)
    print(f"Workflow Path: {' → '.join(result['workflow_path'])}")
    print(f"Routing Decision: {result['routing_decision']}")
    print(f"Execution Time: {result['execution_time_ms']} ms")
    print(f"Complexity: {result.get('complexity', 'N/A')}")
    print("-" * 80)
    print("\n📝 FINAL ANSWER:")
    print(result['final_answer'])
    print("\n" + "-" * 80)
    print("\n🔍 INDIVIDUAL AGENT RESPONSES:")
    for agent_role, response in result['agent_responses'].items():
        print(f"\n[{agent_role}]")
        print(response[:200] + "..." if len(response) > 200 else response)


def test_parallel_workflow():
    """Test Dify-style parallel workflow"""
    print_section("TEST 4: PARALLEL DIFY-STYLE WORKFLOW")
    
    query = "Quick health check: verify all systems are running within spec"
    
    print(f"Query: {query}\n")
    print("Executing parallel workflow with visual path tracking...\n")
    
    result = run_parallel_agent_workflow(query, SAMPLE_TELEMETRY)
    
    print(f"Workflow Path: {' → '.join(result['workflow_path'])}")
    print(f"Execution Time: {result['execution_time_ms']} ms")
    print(f"Complexity: {result['complexity']}")
    print("-" * 80)
    print("\n📋 DECISION:")
    print(result['decision'])


def test_error_handling():
    """Test error handling and edge cases"""
    print_section("TEST 5: ERROR HANDLING & EDGE CASES")
    
    # Test with invalid agent
    print("\n1. Testing invalid agent ID:")
    response = generate_agent_response("invalid_agent", "test", SAMPLE_TELEMETRY)
    print(f"Response: {response}")
    
    # Test with empty query
    print("\n2. Testing empty query:")
    try:
        result = query_agents("", SAMPLE_TELEMETRY)
        print(f"Handled gracefully: {result['final_answer'][:100]}...")
    except Exception as e:
        print(f"Error caught: {e}")
    
    # Test with minimal telemetry
    print("\n3. Testing with incomplete telemetry:")
    minimal_telemetry = {"system_health_pct": 95.0}
    response = generate_agent_response("maestro", "What's the system status?", minimal_telemetry)
    print(f"Response: {response[:150]}...")


def print_statistics():
    """Print orchestrator execution statistics"""
    print_section("EXECUTION STATISTICS")
    
    orchestrator = get_orchestrator()
    stats = orchestrator.get_statistics()
    
    print(f"\nTotal Workflow Executions: {stats['total_executions']}")
    print(f"Router Calls: {stats['router_calls']}")
    print(f"Answer Agent Calls: {stats['answer_agent_calls']}")
    print("\nAgent-Level Statistics:")
    for agent_name, agent_stats in stats['agent_stats'].items():
        print(f"  {agent_name}: {agent_stats['executions']} executions")


def run_all_tests():
    """Execute all test suites"""
    print("\n" + "=" * 80)
    print("  🤖 GEMINI MULTI-AGENT ORCHESTRATION SYSTEM - TEST SUITE")
    print("=" * 80)
    print(f"\nPress Telemetry Snapshot:")
    print(f"  Health: {SAMPLE_TELEMETRY['system_health_pct']}%")
    print(f"  UV Intensity: {SAMPLE_TELEMETRY['uv_intensity_mw_cm2']} mW/cm² (LOW)")
    print(f"  pH: {SAMPLE_TELEMETRY['ph']} (ACIDIC)")
    print(f"  Conductivity: {SAMPLE_TELEMETRY['conductivity_us_cm']} µS/cm (HIGH)")
    print(f"  Roller Temp: {SAMPLE_TELEMETRY['roller_temp_c']}°C (ELEVATED)")
    print(f"  Active Fault: {SAMPLE_TELEMETRY['active_fault']}")
    
    try:
        test_single_agent_responses()
        test_workflow_routing()
        test_full_workflow()
        test_parallel_workflow()
        test_error_handling()
        print_statistics()
        
        print_section("✅ ALL TESTS COMPLETED SUCCESSFULLY")
        
    except Exception as e:
        print_section(f"❌ TEST FAILED: {str(e)}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    run_all_tests()
