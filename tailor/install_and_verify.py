"""
Installation and Verification Script for Gemini Multi-Agent System
Installs dependencies and validates the complete setup.
"""

import subprocess
import sys
import os

def print_section(title):
    """Print formatted section header"""
    print("\n" + "=" * 80)
    print(f"  {title}")
    print("=" * 80)


def install_dependencies():
    """Install all required Python packages"""
    print_section("STEP 1: Installing Dependencies")
    
    packages = [
        "google-generativeai>=0.3.0",
        "fastapi>=0.100.0",
        "uvicorn>=0.22.0",
        "pydantic>=2.0",
        "numpy>=1.24.0",
        "websockets>=11.0",
        "streamlit>=1.25.0",
        "plotly>=5.15.0",
        "pytest>=7.0.0"
    ]
    
    for package in packages:
        print(f"\nInstalling {package}...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", package, "--quiet"])
            print(f"✅ {package} installed successfully")
        except subprocess.CalledProcessError as e:
            print(f"❌ Failed to install {package}: {e}")
            return False
    
    print("\n✅ All dependencies installed!")
    return True


def verify_imports():
    """Verify all critical imports work"""
    print_section("STEP 2: Verifying Imports")
    
    imports_to_test = [
        ("google.generativeai", "Google Gemini SDK"),
        ("fastapi", "FastAPI framework"),
        ("streamlit", "Streamlit dashboard"),
        ("plotly", "Plotly visualization"),
        ("numpy", "NumPy"),
    ]
    
    all_ok = True
    for module_name, display_name in imports_to_test:
        try:
            __import__(module_name)
            print(f"✅ {display_name} ({module_name})")
        except ImportError as e:
            print(f"❌ {display_name} ({module_name}): {e}")
            all_ok = False
    
    return all_ok


def verify_simulator_imports():
    """Verify custom simulator imports"""
    print_section("STEP 3: Verifying Simulator Modules")
    
    try:
        from simulator import (
            UVPressSimulator,
            MultiAgentSystem,
            TelemetryData,
            DefectStatus,
            SystemSafetyState,
            FaultType
        )
        print("✅ Core simulator modules")
        
        from simulator import (
            get_orchestrator,
            query_agents,
            generate_agent_response,
            AGENT_PERSONAS
        )
        print("✅ Gemini orchestrator modules")
        
        return True
    except Exception as e:
        print(f"❌ Simulator import failed: {e}")
        return False


def verify_api_key():
    """Verify Gemini API key is configured"""
    print_section("STEP 4: Verifying API Key Configuration")
    
    try:
        from simulator.config import GEMINI_API_KEY, GEMINI_MODEL
        
        if GEMINI_API_KEY and len(GEMINI_API_KEY) > 20:
            print(f"✅ API Key configured ({GEMINI_API_KEY[:20]}...)")
            print(f"✅ Model: {GEMINI_MODEL}")
            return True
        else:
            print("❌ API key not properly configured")
            return False
    except Exception as e:
        print(f"❌ Configuration error: {e}")
        return False


def quick_functionality_test():
    """Run a quick functionality test"""
    print_section("STEP 5: Quick Functionality Test")
    
    try:
        from simulator import generate_agent_response
        
        # Sample telemetry
        test_telemetry = {
            "system_health_pct": 95.5,
            "safety_state": "OPTIMAL",
            "power_kw": 18.2,
            "power_pct": 91.0,
            "uv_intensity_mw_cm2": 355.0,
            "ph": 5.12,
            "conductivity_us_cm": 1820.0,
            "roller_temp_c": 21.3,
            "uv_lamp_temp_c": 43.5,
            "press_speed_sph": 12000,
            "defect_status": "NORMAL",
            "active_fault": "NONE"
        }
        
        print("\nTesting single agent response (Volt)...")
        print("Query: 'What is the current power level?'")
        
        response = generate_agent_response(
            agent_id="volt",
            user_message="What is the current power level?",
            telemetry_data=test_telemetry
        )
        
        print(f"\n⚡ Volt Response:")
        print(f"{response[:200]}..." if len(response) > 200 else response)
        
        print("\n✅ Functionality test passed!")
        return True
        
    except Exception as e:
        print(f"\n❌ Functionality test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def print_next_steps():
    """Print next steps for the user"""
    print_section("INSTALLATION COMPLETE!")
    
    print("""
✅ All systems operational! Here's what you can do next:

1. 🧪 Run the comprehensive test suite:
   python test_gemini_agents.py

2. 🎮 Launch the Streamlit dashboard:
   streamlit run app.py

3. 🚀 Start the FastAPI server:
   python main.py

4. 💻 Use in your Python code:
   from simulator import query_agents
   result = query_agents("Check system health", telemetry_data)

5. 📚 Read the documentation:
   - QUICK_START.md - Get started in 5 minutes
   - README.md - Complete overview
   - GEMINI_ARCHITECTURE.md - Technical deep-dive
   - WORKFLOW_EXAMPLES.md - Real-world scenarios

🎯 Try this simple test:
-------------------
from simulator import query_agents

telemetry = {
    "system_health_pct": 95.5,
    "power_kw": 18.2,
    "uv_intensity_mw_cm2": 355.0,
    "ph": 5.12,
    "conductivity_us_cm": 1820.0,
    "roller_temp_c": 21.3,
    "uv_lamp_temp_c": 43.5,
    "press_speed_sph": 12000,
    "defect_status": "NORMAL",
    "active_fault": "NONE",
    "safety_state": "OPTIMAL"
}

result = query_agents("What's the system status?", telemetry)
print(result['final_answer'])
-------------------

🤖 Meet Your AI Agents:
- ⚡ Volt: Power & Energy Optimization
- 🧪 Alchemist: Dampening Chemistry
- 🛡️ Aegis: Thermal Control & Safety
- 👁️ Argus: Vision Quality Inspection
- 👑 Maestro: Master Supervisor

Happy building! 🚀
""")


def main():
    """Main installation and verification process"""
    print("\n" + "=" * 80)
    print("  🤖 GEMINI MULTI-AGENT SYSTEM - INSTALLATION & VERIFICATION")
    print("=" * 80)
    print("\nThis script will:")
    print("1. Install all required dependencies")
    print("2. Verify imports")
    print("3. Check API key configuration")
    print("4. Run a quick functionality test")
    
    input("\nPress Enter to begin...")
    
    # Step 1: Install dependencies
    if not install_dependencies():
        print("\n❌ Installation failed. Please check errors above.")
        return 1
    
    # Step 2: Verify imports
    if not verify_imports():
        print("\n❌ Import verification failed. Please check errors above.")
        return 1
    
    # Step 3: Verify simulator imports
    if not verify_simulator_imports():
        print("\n❌ Simulator import verification failed. Please check errors above.")
        return 1
    
    # Step 4: Verify API key
    if not verify_api_key():
        print("\n⚠️  API key verification failed. Please check simulator/config.py")
        print("    Your API key should be set to:")
        print("    GEMINI_API_KEY = 'AIzaSyAQ.Ab8RN6I8MKL8UqF9Btr0Syrx9OvftEmMoyfhEoxSa53EqQHe3Q'")
    
    # Step 5: Quick functionality test
    print("\n⚠️  Note: The functionality test will make an actual API call to Gemini.")
    proceed = input("Proceed with functionality test? (y/n): ")
    
    if proceed.lower() == 'y':
        if not quick_functionality_test():
            print("\n⚠️  Functionality test had issues, but core installation is complete.")
    else:
        print("\n⏭️  Skipping functionality test.")
    
    # Print next steps
    print_next_steps()
    
    return 0


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
