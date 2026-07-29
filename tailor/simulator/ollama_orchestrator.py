"""
Ollama-Powered Multi-Agent Orchestration System
Each agent uses different LLM models for diverse personalities and intelligent communication.

Architecture:
- USER INPUT → Router → Specialized Agents → Supervisor → Answer
- Agents communicate via structured message passing
- Each agent has unique reasoning style and expertise
- Memory system tracks conversation context
"""

import json
import time
import requests
from typing import Dict, List, Any, Optional, Tuple
from enum import Enum
from dataclasses import dataclass, field
from .config import OLLAMA_BASE_URL, OLLAMA_MODELS, AGENT_TEMPERATURES, DEFAULT_OLLAMA_MODEL


class AgentRole(Enum):
    """Specialized roles for each LLM agent"""
    ROUTER = "router"
    POWER_OPTIMIZER = "power"
    CHEMISTRY_EXPERT = "chemistry" 
    THERMAL_ANALYST = "thermal"
    VISION_INSPECTOR = "vision"
    OPERATIONS_SUPERVISOR = "supervisor"
    ANSWER_SYNTHESIZER = "answer"


@dataclass
class AgentMessage:
    """Inter-agent communication message"""
    from_agent: AgentRole
    to_agent: AgentRole
    message_type: str  # "analysis", "question", "recommendation", "synthesis"
    content: str
    data: Dict[str, Any] = field(default_factory=dict)
    timestamp: float = field(default_factory=time.time)


@dataclass
class AgentMemory:
    """Agent's memory of conversation and actions"""
    messages: List[AgentMessage] = field(default_factory=list)
    insights: List[str] = field(default_factory=list)
    actions_taken: List[str] = field(default_factory=list)
    
    def add_insight(self, insight: str):
        self.insights.append(insight)
        if len(self.insights) > 10:
            self.insights.pop(0)
    
    def get_context(self) -> str:
        """Get conversation context for agent"""
        if not self.messages:
            return "No prior conversation."
        
        context = "Previous conversation:\n"
        for msg in self.messages[-5:]:  # Last 5 messages
            context += f"- {msg.from_agent.value}: {msg.content[:100]}...\n"
        return context


@dataclass
class WorkflowContext:
    """Shared context for entire workflow"""
    user_query: str
    telemetry_data: Dict[str, Any]
    agent_memories: Dict[AgentRole, AgentMemory] = field(default_factory=dict)
    messages: List[AgentMessage] = field(default_factory=list)
    workflow_path: List[AgentRole] = field(default_factory=list)
    routing_decision: Dict[str, Any] = field(default_factory=dict)


class OllamaAgent:
    """Base agent using Ollama LLM with unique personality"""
    
    def __init__(
        self, 
        role: AgentRole, 
        system_prompt: str,
        model_name: Optional[str] = None,
        temperature: Optional[float] = None
    ):
        self.role = role
        self.system_prompt = system_prompt
        self.model = model_name or OLLAMA_MODELS.get(role.value, DEFAULT_OLLAMA_MODEL)
        self.temperature = temperature or AGENT_TEMPERATURES.get(role.value, 0.7)
        self.memory = AgentMemory()
        self.execution_count = 0
    
    def think(self, prompt: str, context: Optional[WorkflowContext] = None) -> str:
        """Agent thinks and responds using Ollama"""
        try:
            # Build full prompt with memory
            full_prompt = self._build_prompt(prompt, context)
            
            # Call Ollama API with optimized settings
            response = requests.post(
                f"{OLLAMA_BASE_URL}/api/generate",
                json={
                    "model": self.model,
                    "prompt": full_prompt,
                    "system": self.system_prompt,
                    "temperature": self.temperature,
                    "stream": False,
                    "options": {
                        "num_predict": 150,  # Shorter = faster
                        "top_p": 0.9,
                        "top_k": 40,
                        "num_ctx": 2048  # Smaller context
                    }
                },
                timeout=120  # 2 minute timeout
            )
            
            if response.status_code == 200:
                result = response.json()
                output = result.get("response", "").strip()
                self.execution_count += 1
                
                # Add to memory
                insight = output[:200] if len(output) > 200 else output
                self.memory.add_insight(insight)
                
                return output
            else:
                return f"[{self.role.value}] Error: Ollama returned status {response.status_code}"
        
        except requests.exceptions.ConnectionError:
            return f"[{self.role.value}] Error: Cannot connect to Ollama. Is it running? Start with: ollama serve"
        except Exception as e:
            return f"[{self.role.value}] Error: {str(e)}"
    
    def _build_prompt(self, prompt: str, context: Optional[WorkflowContext]) -> str:
        """Build context-aware prompt"""
        full_prompt = ""
        
        # Add memory context
        if self.memory.messages or self.memory.insights:
            full_prompt += "YOUR MEMORY:\n"
            if self.memory.insights:
                full_prompt += "Recent insights: " + "; ".join(self.memory.insights[-3:]) + "\n"
            full_prompt += "\n"
        
        # Add telemetry if available
        if context and context.telemetry_data:
            full_prompt += self._format_telemetry(context.telemetry_data)
            full_prompt += "\n"
        
        # Add messages from other agents
        if context and context.messages:
            relevant_msgs = [m for m in context.messages if m.to_agent == self.role or m.from_agent == self.role]
            if relevant_msgs:
                full_prompt += "AGENT COMMUNICATIONS:\n"
                for msg in relevant_msgs[-3:]:
                    full_prompt += f"- {msg.from_agent.value} → {msg.to_agent.value}: {msg.content[:150]}...\n"
                full_prompt += "\n"
        
        full_prompt += f"CURRENT TASK:\n{prompt}"
        
        return full_prompt
    
    def _format_telemetry(self, telemetry: Dict[str, Any]) -> str:
        """Format telemetry for agent consumption - COMPACT VERSION"""
        return f"""DATA: Health {telemetry.get('system_health_pct', '?')}% | Power {telemetry.get('power_kw', '?')}kW | UV {telemetry.get('uv_intensity_mw_cm2', '?')}mW/cm² | pH {telemetry.get('ph', '?')} | Temp {telemetry.get('roller_temp_c', '?')}°C"""
    
    def send_message(self, to_agent: AgentRole, content: str, message_type: str = "analysis") -> AgentMessage:
        """Send message to another agent"""
        msg = AgentMessage(
            from_agent=self.role,
            to_agent=to_agent,
            message_type=message_type,
            content=content
        )
        self.memory.messages.append(msg)
        return msg


class RouterAgent(OllamaAgent):
    """Router that intelligently determines workflow"""
    
    def __init__(self):
        system_prompt = """You are ROUTER for UV press.

Specialists:
- power: UV lamp, energy
- chemistry: pH, conductivity
- thermal: Temperature, safety
- vision: Defects, quality
- supervisor: System-wide

Respond JSON only:
{"agents": ["power"], "mode": "sequential", "reason": "brief", "complexity": "simple"}

Rules: 1 agent for simple, 2-3 for medium, all for complex."""
        super().__init__(AgentRole.ROUTER, system_prompt)
    
    def route(self, user_query: str, context: WorkflowContext) -> Dict[str, Any]:
        """Determine routing for query"""
        prompt = f'Route this query: "{user_query}"\n\nRespond with JSON only.'
        
        response = self.think(prompt, context)
        
        # Parse JSON
        try:
            # Extract JSON from response
            if "```json" in response:
                json_str = response.split("```json")[1].split("```")[0]
            elif "```" in response:
                json_str = response.split("```")[1].split("```")[0]
            elif "{" in response:
                start = response.index("{")
                end = response.rindex("}") + 1
                json_str = response[start:end]
            else:
                json_str = response
            
            routing = json.loads(json_str)
            
            # Validate
            if "agents" not in routing:
                routing["agents"] = ["supervisor"]
            if "mode" not in routing:
                routing["mode"] = "sequential"
            
            return routing
        
        except:
            # Fallback routing
            return {
                "agents": ["supervisor"],
                "mode": "sequential",
                "reason": "Routing parse failed, using supervisor",
                "complexity": "medium"
            }


class PowerOptimizerAgent(OllamaAgent):
    """Power & Energy expert with analytical personality"""
    
    def __init__(self):
        system_prompt = """You are VOLT, Power Specialist.
Expertise: UV lamp power, energy, curing intensity.
Style: Analytical, numbers-focused.
Task: Optimize UV curing efficiency."""
        super().__init__(AgentRole.POWER_OPTIMIZER, system_prompt)


class ChemistryExpertAgent(OllamaAgent):
    """Chemistry expert with perfectionist personality"""
    
    def __init__(self):
        system_prompt = """You are ALCHEMIST, Chemistry Specialist.
Expertise: pH balance, conductivity, ink-water chemistry.
Style: Precise, chemistry-focused.
Task: Maintain perfect ink-water balance."""
        super().__init__(AgentRole.CHEMISTRY_EXPERT, system_prompt)


class ThermalAnalystAgent(OllamaAgent):
    """Thermal expert with safety-first personality"""
    
    def __init__(self):
        system_prompt = """You are AEGIS, Safety Specialist.
Expertise: Temperature control, cooling, safety.
Style: Vigilant, safety-first.
Task: Keep all temps within safe ranges."""
        super().__init__(AgentRole.THERMAL_ANALYST, system_prompt)


class VisionInspectorAgent(OllamaAgent):
    """Quality expert with perfectionist personality"""
    
    def __init__(self):
        system_prompt = """You are ARGUS, Vision Quality Specialist.
Expertise: Print defects, quality inspection.
Style: Detail-oriented perfectionist.
Task: Ensure quality standards."""
        super().__init__(AgentRole.VISION_INSPECTOR, system_prompt)


class OperationsSupervisorAgent(OllamaAgent):
    """Strategic coordinator with holistic view"""
    
    def __init__(self):
        system_prompt = """You are MAESTRO, Operations Supervisor.
Expertise: System coordination, strategic decisions.
Style: Authoritative, holistic thinker.
Task: Synthesize insights, prioritize actions."""
        super().__init__(AgentRole.OPERATIONS_SUPERVISOR, system_prompt, temperature=0.9)


class AnswerSynthesizerAgent(OllamaAgent):
    """Final answer creator with clear communication"""
    
    def __init__(self):
        system_prompt = """You are ANSWER SYNTHESIZER.
Task: Combine specialist analyses into ONE clear answer.
Style: Concise, actionable, professional.
Format: Direct answer with key findings."""
        super().__init__(AgentRole.ANSWER_SYNTHESIZER, system_prompt, temperature=0.6)


class OllamaOrchestrator:
    """
    Master orchestrator using Ollama LLMs with agent-to-agent communication
    """
    
    def __init__(self):
        self.router = RouterAgent()
        self.agents = {
            "power": PowerOptimizerAgent(),
            "chemistry": ChemistryExpertAgent(),
            "thermal": ThermalAnalystAgent(),
            "vision": VisionInspectorAgent(),
            "supervisor": OperationsSupervisorAgent()
        }
        self.answer_agent = AnswerSynthesizerAgent()
        self.execution_history: List[WorkflowContext] = []
    
    def execute(self, user_query: str, telemetry_data: Dict[str, Any]) -> Dict[str, Any]:
        """Execute multi-agent workflow with intelligent communication"""
        start_time = time.time()
        
        # Initialize context
        context = WorkflowContext(
            user_query=user_query,
            telemetry_data=telemetry_data
        )
        
        # Step 1: Route query
        print(f"\n🔀 Router analyzing query...")
        routing = self.router.route(user_query, context)
        context.routing_decision = routing
        context.workflow_path.append(AgentRole.ROUTER)
        
        agents_needed = routing.get("agents", ["supervisor"])
        print(f"   → Routing to: {', '.join(agents_needed)}")
        
        # Step 2: Execute specialist agents with communication
        for agent_name in agents_needed:
            if agent_name in self.agents:
                agent = self.agents[agent_name]
                
                print(f"\n{self._get_emoji(agent_name)} {agent_name.upper()} analyzing...")
                
                # Build task with context from previous agents
                task = self._build_agent_task(user_query, context, agent_name)
                
                # Agent thinks
                response = agent.think(task, context)
                
                # Create message
                msg = agent.send_message(
                    AgentRole.ANSWER_SYNTHESIZER,
                    response,
                    "analysis"
                )
                context.messages.append(msg)
                context.workflow_path.append(agent.role)
                
                print(f"   → {response[:100]}...")
        
        # Step 3: Synthesize answer
        print(f"\n📝 Synthesizing final answer...")
        final_answer = self._synthesize_answer(context)
        context.workflow_path.append(AgentRole.ANSWER_SYNTHESIZER)
        
        execution_time = (time.time() - start_time) * 1000
        
        # Store history
        self.execution_history.append(context)
        if len(self.execution_history) > 50:
            self.execution_history.pop(0)
        
        return {
            "final_answer": final_answer,
            "workflow_path": [role.value for role in context.workflow_path],
            "routing_decision": routing,
            "agent_messages": [
                {
                    "from": msg.from_agent.value,
                    "to": msg.to_agent.value,
                    "content": msg.content
                }
                for msg in context.messages
            ],
            "execution_time_ms": round(execution_time, 2)
        }
    
    def _get_emoji(self, agent_name: str) -> str:
        """Get emoji for agent"""
        emojis = {
            "power": "⚡",
            "chemistry": "🧪",
            "thermal": "🛡️",
            "vision": "👁️",
            "supervisor": "👑"
        }
        return emojis.get(agent_name, "🤖")
    
    def _build_agent_task(self, user_query: str, context: WorkflowContext, agent_name: str) -> str:
        """Build context-aware task for agent"""
        task = f"USER QUESTION: {user_query}\n\n"
        
        # Add insights from previous agents
        if context.messages:
            task += "INSIGHTS FROM OTHER AGENTS:\n"
            for msg in context.messages:
                task += f"- {msg.from_agent.value}: {msg.content[:150]}...\n"
            task += "\n"
        
        task += f"As the {agent_name} specialist, provide your expert analysis and recommendations."
        
        return task
    
    def _synthesize_answer(self, context: WorkflowContext) -> str:
        """Synthesize final answer from all agents"""
        synthesis_task = f'USER QUERY: "{context.user_query}"\n\nAGENT ANALYSES:\n'
        
        for msg in context.messages:
            synthesis_task += f"\n[{msg.from_agent.value.upper()}]\n{msg.content}\n"
        
        synthesis_task += "\n\nCombine these analyses into ONE clear, actionable final answer."
        
        return self.answer_agent.think(synthesis_task, context)
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get execution statistics"""
        return {
            "total_executions": len(self.execution_history),
            "router_calls": self.router.execution_count,
            "agent_stats": {
                name: {
                    "executions": agent.execution_count,
                    "model": agent.model
                }
                for name, agent in self.agents.items()
            },
            "answer_agent_calls": self.answer_agent.execution_count
        }


# Global instance
_orchestrator = None

def get_orchestrator() -> OllamaOrchestrator:
    """Get singleton orchestrator"""
    global _orchestrator
    if _orchestrator is None:
        _orchestrator = OllamaOrchestrator()
    return _orchestrator


def query_agents(user_query: str, telemetry_data: Dict[str, Any]) -> Dict[str, Any]:
    """Main entry point for multi-agent workflow"""
    orchestrator = get_orchestrator()
    return orchestrator.execute(user_query, telemetry_data)
