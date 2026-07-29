#!/usr/bin/env python3
"""
Quick test to verify Ollama connection and model availability
"""

import requests
import json

def test_ollama_connection():
    """Test if Ollama is running and accessible"""
    print("\n" + "="*60)
    print("  TESTING OLLAMA CONNECTION")
    print("="*60)
    
    # Test 1: Is Ollama server running?
    print("\n[TEST 1] Checking if Ollama server is running...")
    try:
        response = requests.get("http://localhost:11434/api/tags", timeout=5)
        if response.status_code == 200:
            print("✅ Ollama server is running!")
            data = response.json()
            models = data.get('models', [])
            print(f"\n   Found {len(models)} installed models:")
            for model in models:
                print(f"   - {model['name']}")
        else:
            print(f"❌ Ollama returned status {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to Ollama!")
        print("\n   To fix:")
        print("   1. Install Ollama from: https://ollama.com/download")
        print("   2. Open a terminal and run: ollama serve")
        print("   3. Keep that terminal open while using the system")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    
    # Test 2: Can we generate text?
    print("\n[TEST 2] Testing text generation with llama3.2:3b...")
    try:
        test_prompt = "Hello! Respond with just 'Hello, I am working!' and nothing else."
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2:3b",
                "prompt": test_prompt,
                "stream": False,
                "options": {
                    "num_predict": 50
                }
            },
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            generated_text = result.get("response", "")
            print("✅ Text generation working!")
            print(f"\n   Model response: {generated_text}")
        elif response.status_code == 404:
            print("❌ Model 'llama3.2:3b' not found!")
            print("\n   To fix:")
            print("   Run: ollama pull llama3.2:3b")
            return False
        else:
            print(f"❌ Generation failed with status {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Generation error: {e}")
        return False
    
    # Test 3: Test agent response
    print("\n[TEST 3] Testing agent response system...")
    try:
        from simulator import generate_agent_response
        
        telemetry = {
            "power_kw": 18.2,
            "uv_intensity_mw_cm2": 355,
            "ph": 5.12,
            "system_health_pct": 95,
            "conductivity_us_cm": 1800,
            "roller_temp_c": 21,
            "uv_lamp_temp_c": 45,
            "press_speed_sph": 12000,
            "defect_status": "NORMAL",
            "active_fault": "NONE",
            "safety_state": "OPTIMAL",
            "power_pct": 91
        }
        
        response = generate_agent_response(
            "volt",
            "What is the current power status?",
            telemetry
        )
        
        if "Error" in response:
            print(f"❌ Agent response error: {response}")
            return False
        else:
            print("✅ Agent system working!")
            print(f"\n   Volt's response:")
            print(f"   {response[:150]}...")
    except Exception as e:
        print(f"❌ Agent system error: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    print("\n" + "="*60)
    print("  ✅ ALL TESTS PASSED!")
    print("="*60)
    print("\nYour Ollama multi-agent system is ready to use!")
    print("\nNext steps:")
    print("  - Run full test: python test_ollama_agents.py")
    print("  - Launch dashboard: streamlit run app.py")
    print("  - For better diversity, download more models: setup_ollama_models.bat")
    print()
    return True

if __name__ == "__main__":
    success = test_ollama_connection()
    exit(0 if success else 1)
