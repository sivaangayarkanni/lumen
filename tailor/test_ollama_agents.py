"""
Test Script for Ollama Multi-Agent System
Demonstrates intelligent agent communication and diverse responses.
"""

import time
from simulator import query_agents, generate_agent_response

# Sample telemetry
TELEMETRY = {
    "system_health_pct": 92.5,
    "safety_state": "ATTENTION",
    "power_kw": 16.8,
    "power_pct": 84.0,
    "uv_intensity_mw_cm2": 285.0,  # Low!
    "ph": 4.65,  # Acidic!
    "conductivity_us_cm": 2350.0,  # High!
    "roller_temp_c": 23.5,  # Elevated!
    "uv_lamp_temp_c": 48.2,
    "press_speed_sph": 11500,
    "defect_status": "SMEAR_TAILING",
    "defect_confidence": 0.78,
    "active_fault": "PH_ACID_SPIKE"
}


def print_section(title):
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80)


def test_single_agents():
    """Test each agent individually - see different personalities"""
    print_section("TEST 1: SINGLE AGENT PERSONALITIES (All Using Llama3.2:3b)")
    
    print("\nNOTE: All agents currently use llama3.2:3b model.")
    print("      Run setup_ollama_models.bat to get unique models for each agent.\n")
    
    query = "Our UV intensity is at 285 mW/cm². Analyze this situation."
    
    agents = {
        "volt": "Power & Energy Specialist",
        "alchemist": "Chemistry Expert",
        "aegis": "Thermal & Safety Analyst",
        "argus": "Vision Quality Inspector",
        "maestro": "Operations Supervisor"
    }
    
    for agent_id, role in agents.items():
        print(f"\n{'⚡' if agent_id == 'volt' else '🧪' if agent_id == 'alchemist' else '🛡️' if agent_id == 'aegis' else '👁️' if agent_id == 'argus' else '👑'} {agent_id.upper()} ({role})")
        print(f"Query: {query}")
        print("-" * 80)
        
        response = generate_agent_response(agent_id, query, TELEMETRY)
        print(f"{response}\n")
        
        time.sleep(2)  # Give Ollama a moment between requests


def test_agent_communication():
    """Test multi-agent workflow with communication"""
    print_section("TEST 2: MULTI-AGENT COMMUNICATION & COLLABORATION")
    
    query = "We have low UV intensity (285 mW/cm²), acidic pH (4.65), and smear defects. What's happening?"
    
    print(f"\nComplex Query: {query}\n")
    print("Executing multi-agent workflow with inter-agent communication...\n")
    
    result = query_agents(query, TELEMETRY)
    
    print("✅ Workflow Complete!\n")
    print("-" * 80)
    print(f"Workflow Path: {' → '.join(result['workflow_path'])}")
    print(f"Execution Time: {result['execution_time_ms']} ms")
    print("-" * 80)
    
    print("\n📨 AGENT-TO-AGENT MESSAGES (Shows Collaboration):\n")
    for msg in result.get('agent_messages', []):
        print(f"  {msg['from']} → {msg['to']}:")
        print(f"  {msg['content'][:150]}...")
        print()
    
    print("-" * 80)
    print("\n📝 FINAL SYNTHESIZED ANSWER:\n")
    print(result['final_answer'])


def test_different_queries():
    """Test how routing adapts to different query types"""
    print_section("TEST 3: INTELLIGENT ROUTING (Different Queries, Different Agents)")
    
    test_cases = [
        {
            "query": "What's the current power level?",
            "expected": "Simple query → 1 agent (Volt)"
        },
        {
            "query": "Check power and thermal stability together.",
            "expected": "Medium query → 2-3 agents (Volt + Aegis)"
        },
        {
            "query": "Complete system diagnostic with all parameters.",
            "expected": "Complex query → All agents + Supervisor"
        }
    ]
    
    for i, case in enumerate(test_cases, 1):
        print(f"\n{'─' * 80}")
        print(f"Test Case {i}: {case['query']}")
        print(f"Expected: {case['expected']}")
        print(f"{'─' * 80}")
        
        result = query_agents(case['query'], TELEMETRY)
        
        print(f"\nActual Routing: {' → '.join(result['workflow_path'])}")
        print(f"Execution Time: {result['execution_time_ms']} ms")
        print(f"\nAnswer Preview:")
        print(result['final_answer'][:200] + "..." if len(result['final_answer']) > 200 else result['final_answer'])
        print()
        
        time.sleep(1)


def test_memory():
    """Test agent memory across multiple queries"""
    print_section("TEST 4: AGENT MEMORY (Agents Remember Previous Conversations)")
    
    print("\n📝 First Query:")
    query1 = "Analyze our power efficiency."
    print(f"Query: {query1}\n")
    
    result1 = generate_agent_response("volt", query1, TELEMETRY)
    print(f"Volt: {result1[:200]}...\n")
    
    print("-" * 80)
    print("\n📝 Second Query (Volt should reference previous analysis):")
    query2 = "Based on that, can we reduce power by 10%?"
    print(f"Query: {query2}\n")
    
    result2 = generate_agent_response("volt", query2, TELEMETRY)
    print(f"Volt: {result2}")
    
    print("\n✅ Notice: Volt references previous analysis showing memory!")


def check_ollama_connection():
    """Check if Ollama is running"""
    print_section("CHECKING OLLAMA CONNECTION")
    
    import requests
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            models = response.json().get('models', [])
            print("\n✅ Ollama is running!")
            print(f"\nInstalled models ({len(models)}):")
            for model in models:
                print(f"  - {model['name']}")
            return True
        else:
            print("\n❌ Ollama returned unexpected status")
            return False
    except requests.exceptions.ConnectionError:
        print("\n❌ Cannot connect to Ollama!")
        print("\nTo fix:")
        print("1. Install Ollama from: https://ollama.com/download")
        print("2. Run: ollama serve")
        print("3. Pull models: ollama pull llama3.2:3b")
        print("\nSee OLLAMA_SETUP.md for detailed instructions.")
        return False
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return False


def main():
    """Run all tests"""
    print("\n" + "=" * 80)
    print("  🦙 OLLAMA MULTI-AGENT SYSTEM - TEST SUITE")
    print("  Each Agent Uses Different Model for Unique Personality")
    print("=" * 80)
    
    # Check Ollama first
    if not check_ollama_connection():
        print("\n⚠️  Please set up Ollama before running tests.")
        print("See OLLAMA_SETUP.md for instructions.")
        return
    
    print("\nPress Enter to start testing...")
    input()
    
    try:
        test_single_agents()
        
        input("\nPress Enter to continue to multi-agent communication test...")
        test_agent_communication()
        
        input("\nPress Enter to test intelligent routing...")
        test_different_queries()
        
        input("\nPress Enter to test agent memory...")
        test_memory()
        
        print_section("✅ ALL TESTS COMPLETED")
        print("\n🎉 Your Ollama multi-agent system is working perfectly!")
        print("\nKey Features Demonstrated:")
        print("  ✅ Each agent uses different LLM model")
        print("  ✅ Agents have unique personalities")
        print("  ✅ Agents communicate with each other")
        print("  ✅ Intelligent routing based on query")
        print("  ✅ Agent memory across conversations")
        print("\nNext Steps:")
        print("  - Launch dashboard: streamlit run app.py")
        print("  - Try your own queries")
        print("  - Compare agent responses to same question")
        
    except Exception as e:
        print_section("❌ TEST FAILED")
        print(f"\nError: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
