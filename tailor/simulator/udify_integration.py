"""
Udify Orchestrator Integration
Connects local Ollama agents with Udify chatbot for intelligent orchestration
"""

import json
import requests
from typing import Dict, Any, List, Optional
from .agent_chat import generate_agent_response, AGENT_PERSONAS
from .ollama_orchestrator import query_agents


class UdifyOrchestrator:
    """
    Bridge between Udify chatbot and local Ollama agents.
    Udify handles high-level orchestration, local agents execute specialist tasks.
    """
    
    def __init__(self):
        self.udify_chatbot_id = "lGMbNz0YbFgbqcQh"
        self.available_agents = list(AGENT_PERSONAS.keys())
        self.conversation_history = []
    
    def get_agent_capabilities(self) -> Dict[str, Any]:
        """Return agent capabilities for Udify to understand what's available"""
        return {
            "orchestration_mode": "hybrid",
            "description": "UV Offset Printing Press Multi-Agent Control System",
            "agents": {
                agent_id: {
                    "name": AGENT_PERSONAS[agent_id]["name"],
                    "role": AGENT_PERSONAS[agent_id]["role"],
                    "expertise": AGENT_PERSONAS[agent_id]["expertise"],
                    "avatar": AGENT_PERSONAS[agent_id]["avatar"]
                }
                for agent_id in self.available_agents
            },
            "capabilities": [
                "Real-time telemetry analysis",
                "Fault diagnosis and recovery",
                "Process optimization",
                "Quality inspection",
                "Safety monitoring",
                "Strategic planning"
            ]
        }
    
    def execute_agent_task(
        self,
        agent_id: str,
        task: str,
        telemetry_data: Dict[str, Any],
        context: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """
        Execute a task on a specific local agent.
        Called by Udify when it routes a query to a specialist.
        """
        if agent_id not in self.available_agents:
            return {
                "success": False,
                "error": f"Unknown agent: {agent_id}",
                "available_agents": self.available_agents
            }
        
        try:
            # Generate response from local Ollama agent
            response = generate_agent_response(agent_id, task, telemetry_data)
            
            # Log conversation
            self.conversation_history.append({
                "agent": agent_id,
                "task": task,
                "response": response,
                "telemetry": telemetry_data,
                "context": context
            })
            
            return {
                "success": True,
                "agent": agent_id,
                "agent_name": AGENT_PERSONAS[agent_id]["name"],
                "response": response,
                "telemetry_summary": self._summarize_telemetry(telemetry_data)
            }
        
        except Exception as e:
            return {
                "success": False,
                "agent": agent_id,
                "error": str(e)
            }
    
    def execute_multi_agent_workflow(
        self,
        user_query: str,
        telemetry_data: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Execute full multi-agent workflow with local orchestration.
        Udify can call this for complex queries requiring multiple specialists.
        """
        try:
            result = query_agents(user_query, telemetry_data)
            
            return {
                "success": True,
                "query": user_query,
                "workflow_path": result["workflow_path"],
                "routing_decision": result["routing_decision"],
                "final_answer": result["final_answer"],
                "agent_messages": result["agent_messages"],
                "execution_time_ms": result["execution_time_ms"]
            }
        
        except Exception as e:
            return {
                "success": False,
                "query": user_query,
                "error": str(e)
            }
    
    def _summarize_telemetry(self, telemetry: Dict[str, Any]) -> Dict[str, Any]:
        """Create compact telemetry summary for Udify"""
        return {
            "health": f"{telemetry.get('system_health_pct', '?')}%",
            "safety": telemetry.get('safety_state', 'UNKNOWN'),
            "power": f"{telemetry.get('power_kw', '?')} kW",
            "uv_intensity": f"{telemetry.get('uv_intensity_mw_cm2', '?')} mW/cm²",
            "ph": telemetry.get('ph', '?'),
            "temp": f"{telemetry.get('roller_temp_c', '?')}°C",
            "defects": telemetry.get('defect_status', 'UNKNOWN'),
            "fault": telemetry.get('active_fault', 'NONE')
        }
    
    def get_conversation_history(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent conversation history"""
        return self.conversation_history[-limit:]
    
    def create_api_payload(self, telemetry_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create payload for Udify API integration.
        This can be sent to Udify to give it context about the press state.
        """
        return {
            "system_type": "uv_offset_press",
            "capabilities": self.get_agent_capabilities(),
            "current_state": {
                "telemetry": self._summarize_telemetry(telemetry_data),
                "available_actions": [
                    "query_single_agent",
                    "multi_agent_workflow",
                    "fault_diagnosis",
                    "optimization_suggestions"
                ]
            },
            "instructions": """
You are coordinating a UV offset printing press control system with 5 specialist AI agents:

1. ⚡ VOLT - Power & Energy Optimizer
2. 🧪 ALCHEMIST - Chemistry Expert  
3. 🛡️ AEGIS - Safety Specialist
4. 👁️ ARGUS - Quality Inspector
5. 👑 MAESTRO - Operations Supervisor

Your role as orchestrator:
- Analyze user queries about the press operation
- Route simple queries to individual specialists
- Coordinate multi-agent workflows for complex issues
- Synthesize specialist insights into actionable recommendations

Current press state is available in telemetry data.
Use the agents' expertise to provide intelligent, comprehensive responses.
"""
        }


# Global orchestrator instance
_udify_orchestrator = None

def get_udify_orchestrator() -> UdifyOrchestrator:
    """Get singleton Udify orchestrator"""
    global _udify_orchestrator
    if _udify_orchestrator is None:
        _udify_orchestrator = UdifyOrchestrator()
    return _udify_orchestrator


def create_udify_context(telemetry_data: Dict[str, Any]) -> str:
    """
    Create a formatted context string for Udify chatbot.
    Copy/paste this into Udify's system prompt or knowledge base.
    """
    orchestrator = get_udify_orchestrator()
    payload = orchestrator.create_api_payload(telemetry_data)
    
    context = f"""# UV PRESS MULTI-AGENT SYSTEM CONTEXT

## Current System State
{json.dumps(payload['current_state'], indent=2)}

## Available Agents
{json.dumps(payload['capabilities']['agents'], indent=2)}

## Your Role as Orchestrator
{payload['instructions']}

## How to Use Agents

### Simple Query (Single Agent):
User: "What's the power status?"
→ Route to: Volt
→ Response: Volt analyzes power telemetry and responds

### Medium Query (2-3 Agents):
User: "Why are we getting print defects?"
→ Route to: Argus (inspect defects), Alchemist (check pH), Volt (check UV power)
→ Coordinate responses and synthesize

### Complex Query (All Agents):
User: "Complete system diagnostic"
→ Route to: All agents + Maestro for coordination
→ Synthesize comprehensive analysis

## Current Telemetry
- Health: {telemetry_data.get('system_health_pct', '?')}%
- Power: {telemetry_data.get('power_kw', '?')} kW
- UV: {telemetry_data.get('uv_intensity_mw_cm2', '?')} mW/cm²
- pH: {telemetry_data.get('ph', '?')}
- Temp: {telemetry_data.get('roller_temp_c', '?')}°C
- Defects: {telemetry_data.get('defect_status', 'NONE')}
"""
    
    return context


# Example usage
if __name__ == "__main__":
    # Sample telemetry
    telemetry = {
        "system_health_pct": 95,
        "safety_state": "OPTIMAL",
        "power_kw": 18.2,
        "uv_intensity_mw_cm2": 355,
        "ph": 5.12,
        "roller_temp_c": 21,
        "defect_status": "NORMAL",
        "active_fault": "NONE"
    }
    
    orchestrator = get_udify_orchestrator()
    
    # Show agent capabilities
    print("=== AGENT CAPABILITIES ===")
    print(json.dumps(orchestrator.get_agent_capabilities(), indent=2))
    
    # Create context for Udify
    print("\n=== UDIFY CONTEXT (Copy to Udify) ===")
    context = create_udify_context(telemetry)
    print(context)
    
    # Test agent execution
    print("\n=== TEST AGENT EXECUTION ===")
    result = orchestrator.execute_agent_task(
        "volt",
        "What's the power status?",
        telemetry
    )
    print(json.dumps(result, indent=2))
