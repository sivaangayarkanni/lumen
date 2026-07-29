"""
Enhanced Interactive Agent Chat System with Ollama LLM Integration
Supports both individual agent conversations and parallel Dify-style workflows.
Each agent uses different models for diverse personalities.
"""

import time
import requests
from typing import Dict, Any, List
from .ollama_orchestrator import (
    get_orchestrator, 
    query_agents,
    AgentRole,
    OllamaAgent
)
from .config import OLLAMA_BASE_URL, OLLAMA_MODELS, AGENT_TEMPERATURES

# Agent Persona Configurations
AGENT_PERSONAS = {
    "volt": {
        "name": "Volt",
        "role": "Power & Energy Optimizer",
        "avatar": "⚡",
        "color": "#00f2fe",
        "expertise": [
            "UV lamp power calibration",
            "Energy efficiency optimization", 
            "Curing intensity management",
            "Power consumption analysis"
        ],
        "personality": "Analytical and efficiency-focused. Uses technical energy metrics.",
        "greeting": "⚡ Volt here. Ready to optimize your UV curing power systems. What energy metrics can I analyze?"
    },
    "alchemist": {
        "name": "Alchemist",
        "role": "Dampening Fluid Chemist",
        "avatar": "🧪",
        "color": "#ff007f",
        "expertise": [
            "pH balance control (4.8-5.5 range)",
            "Conductivity management",
            "Ink-water emulsification prevention",
            "Chemical dosing strategies"
        ],
        "personality": "Precise and chemistry-obsessed. Treats fountain solution like fine wine.",
        "greeting": "🧪 Alchemist at your service. Let's discuss dampening solution chemistry. pH? Conductivity? What's on your mind?"
    },
    "aegis": {
        "name": "Aegis",
        "role": "Environmental & Safety Guard",
        "avatar": "🛡️",
        "color": "#10b981",
        "expertise": [
            "Thermal monitoring and control",
            "Roller temperature management",
            "UV lamp cooling systems",
            "Safety hazard prevention"
        ],
        "personality": "Safety-first and vigilant. Cool-headed under pressure.",
        "greeting": "🛡️ Aegis reporting. Thermal systems and safety protocols are my domain. What do you need assessed?"
    },
    "argus": {
        "name": "Argus",
        "role": "Vision Quality & Substrate Profiler",
        "avatar": "👁️",
        "color": "#ffb703",
        "expertise": [
            "Optical inline inspection",
            "Print defect classification",
            "Substrate profiling",
            "Quality confidence scoring"
        ],
        "personality": "Eagle-eyed perfectionist. Spots microscopic defects instantly.",
        "greeting": "👁️ Argus watching. I inspect every sheet with precision. What quality concerns should I investigate?"
    },
    "maestro": {
        "name": "Maestro",
        "role": "Master Press Operations Supervisor",
        "avatar": "👑",
        "color": "#f59e0b",
        "expertise": [
            "System-wide orchestration",
            "Multi-agent coordination",
            "Strategic operational guidance",
            "Cross-domain problem solving"
        ],
        "personality": "Experienced and authoritative. Thinks holistically about the entire press system.",
        "greeting": "👑 Maestro conducting the symphony. I coordinate all press operations. How can I help harmonize your workflow?"
    }
}


def generate_agent_response(
    agent_id: str, 
    user_message: str, 
    telemetry_data: Dict[str, Any]
) -> str:
    """
    Generate response from a specific agent using Ollama LLM.
    
    Args:
        agent_id: Agent identifier (volt, alchemist, aegis, argus, maestro)
        user_message: User's chat message
        telemetry_data: Current press telemetry dictionary
    
    Returns:
        Agent's response string
    """
    if agent_id not in AGENT_PERSONAS:
        return "Error: Unknown agent. Available agents: volt, alchemist, aegis, argus, maestro"
    
    persona = AGENT_PERSONAS[agent_id]
    
    # Map agent_id to model
    model_map = {
        "volt": "power",
        "alchemist": "chemistry",
        "aegis": "thermal",
        "argus": "vision",
        "maestro": "supervisor"
    }
    
    model_key = model_map.get(agent_id, "supervisor")
    model = OLLAMA_MODELS.get(model_key, "llama3.2:3b")
    temperature = AGENT_TEMPERATURES.get(model_key, 0.7)
    
    # Build SIMPLIFIED system prompt (shorter = faster)
    system_prompt = f"""You are {persona['name']}, {persona['role']}.

EXPERTISE: {', '.join(persona['expertise'][:2])}
STYLE: {persona['personality'][:50]}

CURRENT DATA:
Health: {telemetry_data.get('system_health_pct', 'N/A')}% | Safety: {telemetry_data.get('safety_state', 'N/A')}
Power: {telemetry_data.get('power_kw', 'N/A')}kW | UV: {telemetry_data.get('uv_intensity_mw_cm2', 'N/A')}mW/cm²
pH: {telemetry_data.get('ph', 'N/A')} | Temp: {telemetry_data.get('roller_temp_c', 'N/A')}°C
Defects: {telemetry_data.get('defect_status', 'N/A')} | Fault: {telemetry_data.get('active_fault', 'N/A')}

Instructions: Be concise, technical, and focus on your domain."""
    
    try:
        # Simplified prompt for faster response
        user_prompt = f"{user_message}"
        
        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/generate",
            json={
                "model": model,
                "prompt": user_prompt,
                "system": system_prompt,
                "temperature": temperature,
                "stream": False,
                "options": {
                    "num_predict": 150,  # Shorter responses = faster
                    "top_p": 0.9,
                    "num_ctx": 2048  # Smaller context window
                }
            },
            timeout=120  # 2 minute timeout
        )
        
        if response.status_code == 200:
            result = response.json()
            return result.get("response", "").strip()
        else:
            return f"[{persona['avatar']} {persona['name']}] Error: Ollama returned status {response.status_code}"
    
    except requests.exceptions.ConnectionError:
        return f"[{persona['avatar']} {persona['name']}] Error: Cannot connect to Ollama. Is it running? Start with: ollama serve"
    except Exception as e:
        return f"[{persona['avatar']} {persona['name']}] Error: {str(e)}"


def run_parallel_agent_workflow(
    user_query: str, 
    telemetry_data: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Execute the full Dify-style parallel multi-agent workflow using Gemini orchestrator.
    
    This implements the architecture shown in your image:
    USER INPUT → Router LLM → Parallel Specialist LLMs → Answer LLM
    
    Args:
        user_query: User's question or request
        telemetry_data: Current press telemetry data
    
    Returns:
        {
            'decision': Final synthesized answer,
            'workflow_path': List of agents involved,
            'routing': Routing decision details,
            'execution_time_ms': Processing time,
            'agent_insights': Individual agent responses
        }
    """
    try:
        result = query_agents(user_query, telemetry_data)
        
        # Format workflow path for display
        workflow_display = []
        for role_str in result['workflow_path']:
            if 'router' in role_str:
                workflow_display.append("🔀 Router")
            elif 'power' in role_str:
                workflow_display.append("⚡ Volt")
            elif 'chemistry' in role_str:
                workflow_display.append("🧪 Alchemist")
            elif 'thermal' in role_str:
                workflow_display.append("🛡️ Aegis")
            elif 'vision' in role_str:
                workflow_display.append("👁️ Argus")
            elif 'supervisor' in role_str:
                workflow_display.append("👑 Maestro")
            elif 'answer' in role_str:
                workflow_display.append("📝 Answer")
        
        return {
            "decision": result['final_answer'],
            "workflow_path": workflow_display,
            "routing": result['routing_decision'],
            "execution_time_ms": result['execution_time_ms'],
            "agent_insights": result['agent_responses'],
            "complexity": result.get('complexity', 'medium')
        }
    
    except Exception as e:
        return {
            "decision": f"Workflow execution encountered an error: {str(e)}. Please try again.",
            "workflow_path": ["Error"],
            "routing": {"error": str(e)},
            "execution_time_ms": 0,
            "agent_insights": {}
        }


def get_agent_greeting(agent_id: str) -> str:
    """Get the greeting message for a specific agent."""
    if agent_id in AGENT_PERSONAS:
        return AGENT_PERSONAS[agent_id]['greeting']
    return "Hello! I'm ready to assist you."


def list_available_agents() -> List[Dict[str, Any]]:
    """Return list of all available agents with their metadata."""
    return [
        {
            "id": agent_id,
            "name": data["name"],
            "role": data["role"],
            "avatar": data["avatar"],
            "color": data["color"],
            "expertise": data["expertise"]
        }
        for agent_id, data in AGENT_PERSONAS.items()
    ]


# Example usage and testing
if __name__ == "__main__":
    # Sample telemetry for testing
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
    
    print("=" * 80)
    print("TESTING SINGLE AGENT CHAT")
    print("=" * 80)
    
    response = generate_agent_response(
        "volt",
        "What's our current energy efficiency looking like?",
        test_telemetry
    )
    print(f"\n⚡ Volt: {response}\n")
    
    print("=" * 80)
    print("TESTING PARALLEL WORKFLOW")
    print("=" * 80)
    
    workflow_result = run_parallel_agent_workflow(
        "Give me a complete system health check with all parameters",
        test_telemetry
    )
    
    print(f"\nWorkflow Path: {' → '.join(workflow_result['workflow_path'])}")
    print(f"Execution Time: {workflow_result['execution_time_ms']} ms")
    print(f"Complexity: {workflow_result['complexity']}")
    print(f"\nFinal Answer:\n{workflow_result['decision']}")
