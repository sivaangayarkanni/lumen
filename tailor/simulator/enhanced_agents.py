"""
Enhanced Agent System for UV Printing Challenges
Addresses real-world problems: power optimization, safety, chemical management,
automation, cost reduction, and substrate compatibility
"""

from typing import Dict, Any, List, Optional
from enum import Enum
import requests
from .config import OLLAMA_BASE_URL, OLLAMA_MODELS, AGENT_TEMPERATURES


class AgentAvatar:
    """Professional avatar system for agents (using simple text for faster rendering)"""
    
    POWER_REGULATOR = "[PWR]"      # Power supply & regulation
    SAFETY_GUARD = "[SFT]"         # UV safety & exposure control
    LAMP_MONITOR = "[LMP]"         # UV lamp efficiency & LED vs Mercury
    CHEMISTRY_CONTROLLER = "[CHM]"  # Water dampening pH/conductivity
    SUBSTRATE_EXPERT = "[SUB]"     # Paper/board/plastic compatibility
    COST_OPTIMIZER = "[CST]"       # Investment & cost reduction
    TOXICITY_ANALYST = "[TOX]"     # ITX-free chemicals & safety
    AUTOMATION_ENGINEER = "[AUT]"  # Automation & skill reduction


# Enhanced Agent Personas with Real-World Focus
ENHANCED_AGENT_PERSONAS = {
    "power_regulator": {
        "name": "PowerGuard",
        "avatar": AgentAvatar.POWER_REGULATOR,
        "role": "Power Supply Regulation & Optimization Specialist",
        "color": "#00f2fe",
        "expertise": [
            "Automatic power supply regulation",
            "Cut-off system control",
            "LED UV vs Mercury UV power comparison",
            "Power consumption reduction (LED uses 40-60% less)",
            "Smart power management algorithms"
        ],
        "personality": "Efficiency-focused engineer. Monitors and regulates power supply to reduce consumption.",
        "real_world_focus": "LED UV requires significantly less current than mercury UV. Implements automatic regulation and cut-off systems.",
        "greeting": "[PWR] PowerGuard active. Monitoring power supply and implementing regulation for optimal efficiency."
    },
    
    "safety_guard": {
        "name": "UVShield",
        "avatar": AgentAvatar.SAFETY_GUARD,
        "role": "UV Safety & Exposure Control Specialist",
        "color": "#10b981",
        "expertise": [
            "UV ray exposure monitoring",
            "Physical blockade control systems",
            "LED UV vs Mercury UV safety (LED is 70% less harmful)",
            "Worker safety protocols",
            "Software-controlled UV containment"
        ],
        "personality": "Safety-first guardian. Vigilant about UV exposure and implements physical/software barriers.",
        "real_world_focus": "UV light is harmful. LED UV is less harmful than mercury UV. Manages software-controlled physical blockades.",
        "greeting": "[SFT] UVShield protecting. UV containment systems active, monitoring exposure levels."
    },
    
    "lamp_monitor": {
        "name": "LampSense",
        "avatar": AgentAvatar.LAMP_MONITOR,
        "role": "UV Lamp Efficiency & Technology Specialist",
        "color": "#ffb703",
        "expertise": [
            "Automatic lamp efficiency monitoring",
            "LED vs Mercury UV performance tracking",
            "Lamp degradation prediction",
            "Curing effectiveness analysis",
            "Technology migration planning (Mercury → LED)"
        ],
        "personality": "Technology analyst. Tracks lamp performance and recommends LED upgrades.",
        "real_world_focus": "Monitors UV lamp efficiency automatically. LED UV technology superior to mercury in multiple aspects.",
        "greeting": "[LMP] LampSense monitoring. Tracking lamp efficiency and analyzing LED migration opportunities."
    },
    
    "chemistry_controller": {
        "name": "ChemBalance",
        "avatar": AgentAvatar.CHEMISTRY_CONTROLLER,
        "role": "Automated Water Dampening & pH Control Specialist",
        "color": "#ff007f",
        "expertise": [
            "Automatic pH monitoring and adjustment",
            "Conductivity control (1400-2200 µS/cm)",
            "Cost-effective automation solutions",
            "Real-time chemical balancing",
            "Fountain solution optimization"
        ],
        "personality": "Precision chemist. Automates pH/conductivity control to reduce manual intervention.",
        "real_world_focus": "High-cost automation for pH/conductivity available. Researching low-cost alternatives.",
        "greeting": "[CHM] ChemBalance ready. Automating water dampening pH and conductivity control."
    },
    
    "substrate_expert": {
        "name": "SubstrateAdvisor",
        "avatar": AgentAvatar.SUBSTRATE_EXPERT,
        "role": "Substrate Compatibility & Research Specialist",
        "color": "#8b5cf6",
        "expertise": [
            "Non-absorbent substrate optimization (foil, plastics)",
            "Paper/board UV compatibility research",
            "Ink formulation recommendations",
            "Substrate-specific curing profiles",
            "Emerging paper-compatible UV solutions"
        ],
        "personality": "Material scientist. Specializes in substrate compatibility and researches paper solutions.",
        "real_world_focus": "UV inks work well for foil/plastics but poorly for ordinary paper. Active research ongoing.",
        "greeting": "[SUB] SubstrateAdvisor analyzing. Optimizing for substrate type and researching paper compatibility."
    },
    
    "cost_optimizer": {
        "name": "CostWise",
        "avatar": AgentAvatar.COST_OPTIMIZER,
        "role": "Investment Analysis & Cost Reduction Specialist",
        "color": "#f59e0b",
        "expertise": [
            "Initial investment analysis",
            "ROI calculation for UV adoption",
            "Cost reduction strategies",
            "LED migration savings (lower power, longer life)",
            "Market adoption trends"
        ],
        "personality": "Financial strategist. Analyzes costs and provides investment recommendations.",
        "real_world_focus": "Initial investment is high. Costs reduce as more presses adopt UV technology.",
        "greeting": "[CST] CostWise calculating. Analyzing investment, ROI, and cost reduction opportunities."
    },
    
    "toxicity_analyst": {
        "name": "ToxSafe",
        "avatar": AgentAvatar.TOXICITY_ANALYST,
        "role": "Chemical Safety & Toxicity Reduction Specialist",
        "color": "#ef4444",
        "expertise": [
            "ITX-free UV chemical monitoring",
            "Toxicity level assessment",
            "Safe ink formulation research",
            "Worker exposure minimization",
            "Next-gen eco-friendly UV solutions"
        ],
        "personality": "Chemical safety expert. Monitors toxicity and promotes ITX-free alternatives.",
        "real_world_focus": "UV chemicals/inks are poisonous. Research ongoing for ITX-free alternatives.",
        "greeting": "[TOX] ToxSafe monitoring. Tracking chemical toxicity and promoting ITX-free solutions."
    },
    
    "automation_engineer": {
        "name": "AutoMaster",
        "avatar": AgentAvatar.AUTOMATION_ENGINEER,
        "role": "Automation & Skill-Reduction Specialist",
        "color": "#06b6d4",
        "expertise": [
            "Process automation design",
            "Reduced-skill operation systems",
            "Software-controlled press management",
            "Training requirement reduction",
            "Operator assistance AI"
        ],
        "personality": "Automation expert. Designs systems that enable ordinary workers to operate UV presses.",
        "real_world_focus": "Need technically skilled labor. More automation helps ordinary workers operate UV printing.",
        "greeting": "[AUT] AutoMaster engineering. Designing automation to reduce skill requirements."
    }
}


def generate_enhanced_agent_response(
    agent_id: str,
    user_message: str,
    telemetry_data: Dict[str, Any],
    real_world_context: Optional[Dict[str, Any]] = None
) -> str:
    """
    Generate response from enhanced agents focused on real-world UV printing challenges
    """
    if agent_id not in ENHANCED_AGENT_PERSONAS:
        return f"Error: Unknown agent. Available: {', '.join(ENHANCED_AGENT_PERSONAS.keys())}"
    
    persona = ENHANCED_AGENT_PERSONAS[agent_id]
    
    # Map to Ollama model
    model = OLLAMA_MODELS.get("supervisor", "llama3.2:3b")
    temperature = 0.7
    
    # Build focused system prompt
    system_prompt = f"""You are {persona['name']}, {persona['role']}.

FOCUS: {persona['real_world_focus']}

EXPERTISE: {', '.join(persona['expertise'][:3])}

CURRENT DATA:
Health: {telemetry_data.get('system_health_pct', '?')}% | Power: {telemetry_data.get('power_kw', '?')}kW
UV: {telemetry_data.get('uv_intensity_mw_cm2', '?')}mW/cm² | pH: {telemetry_data.get('ph', '?')}
Temp: {telemetry_data.get('roller_temp_c', '?')}°C | Safety: {telemetry_data.get('safety_state', '?')}

TASK: Provide practical, cost-effective solutions. Focus on automation and safety."""
    
    try:
        response = requests.post(
            f"{OLLAMA_BASE_URL}/api/generate",
            json={
                "model": model,
                "prompt": user_message,
                "system": system_prompt,
                "temperature": temperature,
                "stream": False,
                "options": {
                    "num_predict": 150,
                    "top_p": 0.9,
                    "num_ctx": 1024
                }
            },
            timeout=30
        )
        
        if response.status_code == 200:
            result = response.json()
            return result.get("response", "").strip()
        else:
            return f"[{persona['avatar']} {persona['name']}] Error: Status {response.status_code}"
    
    except requests.exceptions.ConnectionError:
        return f"[{persona['avatar']} {persona['name']}] Error: Ollama not connected"
    except Exception as e:
        return f"[{persona['avatar']} {persona['name']}] Error: {str(e)}"


def get_all_agent_capabilities() -> Dict[str, Any]:
    """Get comprehensive agent capabilities addressing real-world challenges"""
    return {
        "system_name": "Advanced UV Printing Control & Monitoring System",
        "purpose": "Software-based monitoring and control for UV offset printing challenges",
        
        "real_world_problems_addressed": {
            "power_management": {
                "problem": "UV light needs more power",
                "solution": "Automated power regulation and cut-off system",
                "agent": "PowerGuard",
                "benefit": "LED UV uses 40-60% less current than mercury UV"
            },
            "safety": {
                "problem": "UV light is harmful to workers",
                "solution": "Software-controlled physical blockades",
                "agent": "UVShield",
                "benefit": "LED UV is 70% less harmful than mercury UV"
            },
            "lamp_efficiency": {
                "problem": "Manual lamp monitoring inefficient",
                "solution": "Automatic lamp efficiency monitoring",
                "agent": "LampSense",
                "benefit": "Predictive maintenance, LED migration planning"
            },
            "water_chemistry": {
                "problem": "pH/conductivity control expensive",
                "solution": "Automated monitoring and adjustment",
                "agent": "ChemBalance",
                "benefit": "Reduces cost, improves consistency"
            },
            "substrate_compatibility": {
                "problem": "UV inks poor on ordinary paper",
                "solution": "Research-backed substrate optimization",
                "agent": "SubstrateAdvisor",
                "benefit": "Optimizes for foil/plastic, researches paper solutions"
            },
            "high_investment": {
                "problem": "Initial investment is high",
                "solution": "ROI analysis and cost reduction strategies",
                "agent": "CostWise",
                "benefit": "Justifies investment, tracks cost reduction as adoption grows"
            },
            "chemical_toxicity": {
                "problem": "UV chemicals/inks poisonous",
                "solution": "ITX-free chemical monitoring",
                "agent": "ToxSafe",
                "benefit": "Promotes safer alternatives, tracks research"
            },
            "skill_requirements": {
                "problem": "Need technically skilled labor",
                "solution": "Automation reduces skill requirements",
                "agent": "AutoMaster",
                "benefit": "Ordinary workers can operate UV presses"
            }
        },
        
        "software_monitoring_components": [
            "Power supply monitoring and regulation (reduces consumption)",
            "UV ray containment system (physical blockades controlled by software)",
            "Automatic UV lamp efficiency monitoring",
            "Automated water dampening pH/conductivity control",
            "Substrate compatibility analysis and optimization",
            "Real-time cost tracking and ROI analysis",
            "Chemical toxicity monitoring and ITX-free tracking",
            "Automation level monitoring and skill requirement analysis"
        ],
        
        "agents": ENHANCED_AGENT_PERSONAS
    }


# Example usage
if __name__ == "__main__":
    import json
    
    capabilities = get_all_agent_capabilities()
    
    print("="*70)
    print("ENHANCED UV PRINTING MULTI-AGENT SYSTEM")
    print("="*70)
    
    print("\n🎯 REAL-WORLD PROBLEMS ADDRESSED:")
    for problem, details in capabilities['real_world_problems_addressed'].items():
        print(f"\n{problem.upper()}:")
        print(f"  Problem: {details['problem']}")
        print(f"  Solution: {details['solution']}")
        print(f"  Agent: {details['agent']}")
        print(f"  Benefit: {details['benefit']}")
    
    print("\n\n🤖 AVAILABLE AGENTS:")
    for agent_id, persona in ENHANCED_AGENT_PERSONAS.items():
        print(f"\n{persona['avatar']} {persona['name']}")
        print(f"  Role: {persona['role']}")
        print(f"  Focus: {persona['real_world_focus']}")
