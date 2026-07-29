# 🤖 Gemini Multi-Agent Orchestration Architecture

## Overview

This system implements an advanced **6-LLM + Answer Agent** architecture using Google's Gemini AI, designed for intelligent, autonomous process control in UV offset printing operations.

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         USER INPUT                              │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
          ┌──────────────────────────┐
          │   🔀 ROUTER AGENT (LLM-0) │
          │   Intelligent Query       │
          │   Routing & Complexity    │
          │   Analysis                │
          └─────────┬────────────────┘
                    │
                    │ (Routes to appropriate specialists)
                    │
        ┌───────────┴───────────┬──────────────┬───────────────┐
        ▼                       ▼              ▼               ▼
┌───────────────┐      ┌───────────────┐  ┌───────────────┐  ┌────────────────┐
│ ⚡ LLM-1       │      │ 🧪 LLM-2       │  │ 🛡️ LLM-3       │  │ 👁️ LLM-4       │
│ Power         │      │ Chemistry     │  │ Thermal       │  │ Vision         │
│ Optimizer     │      │ Expert        │  │ Analyst       │  │ Inspector      │
└───────┬───────┘      └───────┬───────┘  └───────┬───────┘  └────────┬───────┘
        │                      │              │                       │
        └──────────────────────┴──────────────┴───────────────────────┘
                               │
                               │ (Parallel/Sequential Execution)
                               │
                       ┌───────▼──────────┐
                       │  👑 LLM-5         │
                       │  Operations       │
                       │  Supervisor       │
                       │  (Strategic       │
                       │   Coordinator)    │
                       └──────┬───────────┘
                              │
                              │ (Aggregates insights)
                              │
                      ┌───────▼──────────┐
                      │  📝 ANSWER AGENT  │
                      │  Final Response   │
                      │  Synthesizer      │
                      └──────┬───────────┘
                             │
                             ▼
                    ┌────────────────┐
                    │  FINAL ANSWER  │
                    │  to User       │
                    └────────────────┘
```

## 🎯 Agent Specifications

### 🔀 Router Agent (LLM-0)
**Role:** Intelligent query router and workflow orchestrator

**Responsibilities:**
- Analyzes incoming user queries
- Determines which specialist agents are needed
- Decides execution mode (sequential vs parallel)
- Assesses query complexity
- Optimizes workflow path

**Temperature:** 0.3 (low - needs precise routing decisions)

**Output Format:**
```json
{
  "agents_needed": ["POWER_OPTIMIZER", "CHEMISTRY_EXPERT"],
  "execution_mode": "sequential",
  "reasoning": "Query involves power and chemistry parameters",
  "complexity": "medium"
}
```

---

### ⚡ LLM-1: Power & Energy Optimizer Agent
**Codename:** Volt  
**Expertise Domain:** UV curing power systems and energy efficiency

**Core Functions:**
- UV lamp power calibration (8-25 kW range)
- UV intensity optimization (target: 300-450 mW/cm²)
- Polymerization performance tuning
- Energy consumption analysis
- ECO mode strategies

**Personality:** Analytical, efficiency-focused, data-driven

**Key Metrics Monitored:**
- UV Power (kW)
- UV Intensity (mW/cm²)
- Lamp Temperature (°C)
- Power Percentage (%)

**Decision Authority:** Can recommend power adjustments within safety limits

---

### 🧪 LLM-2: Dampening Chemistry Expert Agent
**Codename:** Alchemist  
**Expertise Domain:** Fountain solution chemistry and ink-water balance

**Core Functions:**
- pH balance control (optimal: 4.8-5.5)
- Conductivity management (optimal: 1400-2200 µS/cm)
- Emulsification risk prevention
- Chemical dosing strategies (buffer, concentrate, RO water)

**Personality:** Precise, chemistry-obsessed, quality-focused

**Key Metrics Monitored:**
- pH Level
- Conductivity (µS/cm)
- Solution Temperature (°C)

**Decision Authority:** Can recommend chemical dosing interventions

---

### 🛡️ LLM-3: Thermal Control & Safety Analyst Agent
**Codename:** Aegis  
**Expertise Domain:** Thermal management and environmental safety

**Core Functions:**
- Press roller temperature monitoring (target: ~20.5°C)
- UV lamp thermal control (safe limit: <65°C)
- Chiller cooling loop optimization
- Thermal drift detection
- Safety hazard assessment

**Personality:** Safety-first, vigilant, proactive

**Key Metrics Monitored:**
- Roller Temperature (°C)
- UV Lamp Temperature (°C)
- Chiller Flow Status
- Ambient Temperature (°C)

**Decision Authority:** Can trigger emergency cooling or speed reduction

---

### 👁️ LLM-4: Vision Quality & Defect Inspector Agent
**Codename:** Argus  
**Expertise Domain:** Optical inspection and print quality

**Core Functions:**
- Inline optical inspection analysis
- Print defect classification (smearing, hickies, ghosting, etc.)
- Substrate profiling and compatibility
- Confidence scoring and alert thresholds
- Quality trend analysis

**Personality:** Detail-oriented, perfectionist, eagle-eyed

**Key Metrics Monitored:**
- Defect Status (NORMAL/SMEAR/HICKEY/etc.)
- Defect Confidence (%)
- Print Quality Score
- Substrate Type

**Decision Authority:** Can recommend speed reduction or press halt on critical defects

---

### 👑 LLM-5: Master Operations Supervisor Agent
**Codename:** Maestro  
**Expertise Domain:** System-wide coordination and strategic guidance

**Core Functions:**
- Multi-parameter health synthesis
- Cross-domain trade-off decisions
- Strategic operational guidance
- Conflict resolution between agents
- Long-term optimization strategies

**Personality:** Strategic, experienced, authoritative, holistic thinker

**Temperature:** 0.8 (higher - needs creative problem-solving)

**Key Metrics Monitored:**
- System Health (%)
- Safety State (OPTIMAL/ATTENTION/CRITICAL)
- Active Faults
- Overall Performance Trends

**Decision Authority:** Highest-level strategic decisions, can override specialist recommendations

---

### 📝 Answer Synthesizer Agent (Final LLM)
**Role:** Response synthesis and user communication

**Responsibilities:**
- Combines all specialist agent insights
- Creates coherent, actionable final answers
- Prioritizes critical information
- Formats responses for readability
- Removes technical redundancy

**Temperature:** 0.6 (balanced)

**Output Style:**
- Professional and confident
- Bullet points for clarity
- Specific parameter values included
- Action-oriented recommendations

---

## 🔄 Workflow Execution Modes

### 1. **Sequential Mode**
Agents execute one after another, with each agent receiving context from previous agents.

**Use Cases:**
- Complex queries requiring domain dependencies
- Multi-step analysis (e.g., "Check power, then chemistry, then overall health")
- Diagnostic workflows

**Workflow:**
```
User Query → Router → Agent 1 → Agent 2 → Agent 3 → Supervisor → Answer
```

---

### 2. **Parallel Mode**
Multiple specialist agents execute simultaneously, then results are merged.

**Use Cases:**
- System-wide health checks
- Independent domain queries
- Fast comprehensive analysis

**Workflow:**
```
                    ┌─ Agent 1 ─┐
User Query → Router ├─ Agent 2 ─┤ → Supervisor → Answer
                    └─ Agent 3 ─┘
```

---

## 🧠 Intelligence Features

### Context Propagation
- Each agent receives full telemetry snapshot
- Sequential agents receive previous agent insights
- Shared context prevents redundant analysis

### Adaptive Routing
Router agent dynamically determines:
- **Simple queries:** 1 specialist agent only
- **Medium queries:** 2-3 specialist agents
- **Complex queries:** All specialists + Supervisor

### Complexity Classification
- **Simple:** Single-domain, straightforward questions
- **Medium:** Multi-domain or analytical questions
- **Complex:** System-wide diagnostics, trade-off decisions

---

## 📊 Data Flow

### Input Telemetry Structure
```python
{
    "system_health_pct": 95.5,
    "safety_state": "OPTIMAL",
    "power_kw": 18.2,
    "uv_intensity_mw_cm2": 355.0,
    "ph": 5.12,
    "conductivity_us_cm": 1820.0,
    "roller_temp_c": 21.3,
    "uv_lamp_temp_c": 43.5,
    "press_speed_sph": 12000,
    "defect_status": "NORMAL",
    "active_fault": "NONE"
}
```

### Output Result Structure
```python
{
    "final_answer": "Your complete synthesized answer...",
    "workflow_path": ["router", "llm1_power", "llm5_supervisor", "answer"],
    "routing_decision": {
        "agents_needed": ["POWER_OPTIMIZER"],
        "execution_mode": "sequential",
        "complexity": "simple"
    },
    "agent_responses": {
        "llm1_power": "Power analysis response...",
        "llm5_supervisor": "Supervisor strategic guidance..."
    },
    "execution_time_ms": 2341.52
}
```

---

## 🔧 Configuration

### API Key Setup
Set your Gemini API key in `simulator/config.py`:
```python
GEMINI_API_KEY = "AIzaSyAQ.Ab8RN6I8MKL8UqF9Btr0Syrx9OvftEmMoyfhEoxSa53EqQHe3Q"
```

Or use environment variable:
```bash
export GEMINI_API_KEY="your-key-here"
```

### Model Configuration
```python
GEMINI_MODEL = "gemini-1.5-flash"  # Fast, efficient
GEMINI_TEMPERATURE = 0.7           # Balanced creativity
GEMINI_MAX_TOKENS = 1024           # Response length
```

---

## 🚀 Usage Examples

### Example 1: Single Agent Query
```python
from simulator import generate_agent_response

# Chat with Power Optimizer
response = generate_agent_response(
    agent_id="volt",
    user_message="What's our current energy efficiency?",
    telemetry_data=current_telemetry
)
print(response)
```

### Example 2: Full Multi-Agent Workflow
```python
from simulator import query_agents

# Execute complete workflow
result = query_agents(
    user_query="Give me a complete system health analysis",
    telemetry_data=current_telemetry
)

print(f"Answer: {result['final_answer']}")
print(f"Agents Used: {result['workflow_path']}")
print(f"Time: {result['execution_time_ms']} ms")
```

### Example 3: Parallel Dify-Style Workflow
```python
from simulator import run_parallel_agent_workflow

# Streamlit/web interface style
workflow_result = run_parallel_agent_workflow(
    user_query="Check all parameters and give recommendations",
    telemetry_data=current_telemetry
)

print(f"Workflow: {' → '.join(workflow_result['workflow_path'])}")
print(f"Decision: {workflow_result['decision']}")
```

---

## 🎨 Integration Points

### Streamlit App Integration
The Gemini orchestrator is integrated into the Streamlit app (`app.py`) in the **Interactive AI Agent Chat** tab:

- **Single Agent Mode:** Direct conversation with individual specialists
- **Parallel Workflow Mode:** Full multi-agent orchestration
- **Live Telemetry Context:** All agents receive real-time press data

### FastAPI REST Integration
Integrate into REST endpoints in `main.py`:

```python
from simulator import query_agents

@app.post("/api/agents/query")
def query_multi_agents(query: str):
    telemetry = get_current_telemetry()
    result = query_agents(query, telemetry.to_dict())
    return result
```

### WebSocket Streaming
Stream agent responses via WebSocket for real-time chat:

```python
async def websocket_agent_chat(websocket: WebSocket):
    await websocket.accept()
    while True:
        query = await websocket.receive_text()
        telemetry = get_current_telemetry()
        result = query_agents(query, telemetry.to_dict())
        await websocket.send_json(result)
```

---

## 📈 Performance Metrics

### Execution Time Benchmarks
- **Simple queries:** 800-1500 ms
- **Medium queries:** 1500-3000 ms
- **Complex queries:** 3000-5000 ms

### Token Usage (Approximate)
- Router: ~150 tokens
- Specialist agents: ~300-500 tokens each
- Supervisor: ~400-600 tokens
- Answer synthesizer: ~300-400 tokens

### Cost Optimization
- Uses `gemini-1.5-flash` for cost efficiency
- Adjustable temperature for different use cases
- Token limits prevent runaway costs

---

## 🛡️ Safety & Validation

### Input Validation
- Telemetry data type checking
- Parameter range validation
- Fault injection safety limits

### Agent Safety Limits
- Aegis agent has veto power for safety-critical decisions
- Temperature thresholds trigger automatic safeguards
- Multi-agent consensus for major changes

### Error Handling
- Graceful fallback routing on LLM errors
- Default to Operations Supervisor on routing failures
- Detailed error logging and debugging

---

## 🔮 Future Enhancements

1. **Memory & Learning**
   - Store conversation history
   - Learn from operator feedback
   - Improve routing over time

2. **Proactive Monitoring**
   - Agents initiate alerts without user query
   - Predictive fault detection
   - Trend analysis and forecasting

3. **Multi-Modal Integration**
   - Vision-based defect image analysis
   - Audio alerts for critical events
   - 3D visualization integration

4. **Advanced Orchestration**
   - Hierarchical voting mechanisms
   - Dynamic agent priority adjustment
   - Self-optimizing workflow paths

---

## 📚 References

- **Gemini API Docs:** https://ai.google.dev/docs
- **Multi-Agent Systems:** Research on autonomous agent coordination
- **UV Offset Printing:** Industrial process control standards

---

**Last Updated:** 2024
**Version:** 1.0.0
**License:** MIT
