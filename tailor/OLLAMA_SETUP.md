# 🦙 Ollama Setup Guide: Intelligent Multi-Agent System

## Why Ollama?

**Problem with Gemini:** All agents were giving similar responses because they used the same model.

**Solution with Ollama:** 
- Each agent uses a **different LLM model** with unique personality
- Agents have **memory** and can communicate with each other
- **No API costs** - runs completely locally
- **More intelligent** responses with diverse reasoning styles
- **Better agent-to-agent collaboration**

---

## 🚀 Quick Setup (5 Minutes)

### Step 1: Install Ollama

**Windows:**
1. Download from: https://ollama.com/download/windows
2. Run the installer
3. Ollama will start automatically

**Mac:**
```bash
brew install ollama
```

**Linux:**
```bash
curl -fsSL https://ollama.com/install.sh | sh
```

### Step 2: Download Models (Each Agent Uses Different Model)

Open terminal and run:

```bash
# Router Agent - Fast, accurate routing
ollama pull llama3.2:3b

# Volt (Power Agent) - Analytical, precise
ollama pull mistral:7b

# Alchemist (Chemistry) - Detail-oriented
ollama pull gemma2:2b

# Aegis (Thermal) - Safety-focused
ollama pull phi3:3.8b

# Answer Agent - Clear communication
# (uses llama3.2:3b already pulled)
```

**Optional: Pull all at once**
```bash
ollama pull llama3.2:3b && ollama pull mistral:7b && ollama pull gemma2:2b && ollama pull phi3:3.8b
```

### Step 3: Start Ollama Server

```bash
ollama serve
```

Keep this terminal open! The server needs to run while using the agents.

### Step 4: Test It Works

```bash
ollama list
```

You should see:
```
NAME             SIZE
llama3.2:3b      2.0GB
mistral:7b       4.1GB
gemma2:2b        1.6GB
phi3:3.8b        2.3GB
```

---

## ✅ Verify Installation

Run this Python test:

```python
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

result = query_agents(
    "What's our energy efficiency status?",
    telemetry
)

print(result['final_answer'])
```

You should see **detailed, intelligent analysis** from Volt (power agent) using Mistral model.

---

## 🤖 Agent Model Architecture

### Different Models = Different Personalities

| Agent | Model | Why This Model? | Personality |
|-------|-------|-----------------|-------------|
| 🔀 Router | llama3.2:3b | Fast, accurate classification | Analytical dispatcher |
| ⚡ Volt | mistral:7b | Strong analytical reasoning | Number-focused engineer |
| 🧪 Alchemist | gemma2:2b | Precise, detail-oriented | Meticulous chemist |
| 🛡️ Aegis | phi3:3.8b | Safety-focused reasoning | Vigilant guardian |
| 👁️ Argus | llama3.2:3b | Pattern recognition | Eagle-eyed inspector |
| 👑 Maestro | mistral:7b | Strategic thinking | Experienced master |
| 📝 Answer | llama3.2:3b | Clear communication | Professional synthesizer |

### Why Different Models Matter

**Example Query:** "UV intensity is low"

**Old System (All Gemini):**
- All agents gave similar generic advice
- No unique perspectives
- Repetitive responses

**New System (Different Ollama Models):**
- **Volt (Mistral):** Calculates exact power increase needed, analyzes efficiency curves
- **Alchemist (Gemma2):** Checks if pH imbalance is affecting cure, precise chemistry
- **Aegis (Phi3):** Evaluates if thermal issues contributing, safety-first approach
- **Maestro (Mistral):** Synthesizes all inputs, strategic coordination

**Result:** Diverse, complementary insights!

---

## 🧠 Agent Memory & Communication

### Memory System

Each agent remembers:
- Last 10 insights from previous analyses
- Recent messages from other agents
- Actions taken in past conversations

**Example:**
```python
# First query
result1 = query_agents("Check power efficiency", telemetry)

# Second query - Volt remembers previous analysis!
result2 = query_agents("Now check pH balance", telemetry)
# Alchemist sees Volt's power analysis and correlates!
```

### Agent-to-Agent Communication

Agents send structured messages:

```python
@dataclass
class AgentMessage:
    from_agent: AgentRole      # Who sent it
    to_agent: AgentRole        # Who receives it  
    message_type: str          # "analysis", "recommendation", etc.
    content: str               # The actual message
    timestamp: float           # When
```

**Workflow:**
1. Router determines which agents needed
2. Agents execute sequentially/parallel
3. Each agent sees messages from previous agents
4. Agents build on each other's insights
5. Supervisor synthesizes everything
6. Answer agent creates final response

---

## ⚙️ Configuration

### Change Models (Optional)

Edit `simulator/config.py`:

```python
OLLAMA_MODELS = {
    "router": "llama3.2:3b",
    "power": "mistral:7b",           # Change to "llama3.1:8b" for more creativity
    "chemistry": "gemma2:2b",        # Change to "gemma2:9b" for deeper analysis
    "thermal": "phi3:3.8b",
    "vision": "llama3.2:3b",
    "supervisor": "mistral:7b",      # Change to "mixtral:8x7b" for best strategic thinking
    "answer": "llama3.2:3b"
}
```

### Adjust Personality (Temperature)

```python
AGENT_TEMPERATURES = {
    "router": 0.3,      # Low = deterministic
    "power": 0.7,       # Medium = balanced
    "chemistry": 0.6,   
    "thermal": 0.5,     # Conservative
    "vision": 0.8,      # Creative defect analysis
    "supervisor": 0.9,  # High = strategic creativity
    "answer": 0.6
}
```

**Temperature Guide:**
- 0.0-0.3: Deterministic, factual (routing, safety)
- 0.4-0.7: Balanced (most agents)
- 0.8-1.0: Creative, exploratory (strategic thinking)

---

## 🎮 Usage Examples

### Example 1: Single Agent with Memory

```python
from simulator import generate_agent_response

# First conversation
response1 = generate_agent_response(
    "volt",
    "What's our current power draw?",
    telemetry
)
print(response1)
# Volt (Mistral): "18.2 kW at 91% capacity. Efficiency is excellent..."

# Volt remembers this!
response2 = generate_agent_response(
    "volt",
    "Can we reduce it by 10%?",
    telemetry
)
print(response2)
# Volt: "Based on my previous analysis of 18.2 kW, reducing 10% would bring us to..."
```

### Example 2: Multi-Agent Collaboration

```python
from simulator import query_agents

result = query_agents(
    "We have low UV intensity and acidic pH. Help!",
    telemetry
)

# Router routes to: Volt + Alchemist + Maestro
# Volt analyzes power (using Mistral's analytical strength)
# Alchemist analyzes pH (using Gemma2's precision)  
# Maestro sees both analyses and coordinates (using Mistral's strategy)
# Answer synthesizes into clear guidance

print(result['final_answer'])
```

### Example 3: Watch Agent Communication

```python
result = query_agents("Complete diagnostic", telemetry)

# See which agents were involved
print("Workflow:", ' → '.join(result['workflow_path']))
# Output: router → power → chemistry → thermal → vision → supervisor → answer

# See agent-to-agent messages
for msg in result['agent_messages']:
    print(f"{msg['from']} → {msg['to']}: {msg['content'][:100]}...")
```

---

## 🔧 Troubleshooting

### Issue: "Cannot connect to Ollama"

**Solution:**
```bash
# Make sure Ollama server is running
ollama serve
```

Keep this terminal open while using the system.

### Issue: "Model not found"

**Solution:**
```bash
# Pull the missing model
ollama pull mistral:7b
```

### Issue: Responses are slow

**Causes:**
- Large models (mistral:7b, phi3:3.8b) are slower
- First query always slower (model loading)
- CPU vs GPU performance

**Solutions:**
1. Use smaller models for all agents:
```python
OLLAMA_MODELS = {
    "router": "llama3.2:1b",    # Smallest, fastest
    "power": "llama3.2:3b",
    "chemistry": "gemma2:2b",
    # ... all 3b or smaller
}
```

2. Use GPU acceleration:
```bash
# Ollama automatically uses GPU if available
# Check: nvidia-smi (for NVIDIA GPUs)
```

### Issue: Out of memory

**Solution:** Use smaller models
```bash
ollama pull llama3.2:1b   # Only 1.3GB
ollama pull qwen2:1.5b    # Only 934MB
```

Update config to use these smaller models.

---

## 📊 Performance Comparison

### Gemini (Old System)
- ✅ Fast responses (cloud-based)
- ✅ No local setup
- ❌ All agents similar responses
- ❌ No memory between queries
- ❌ API costs
- ❌ Requires internet

### Ollama (New System)
- ✅ Each agent unique personality
- ✅ Agents communicate with each other
- ✅ Memory across conversations
- ✅ No API costs
- ✅ Works offline
- ✅ More intelligent collaboration
- ⚠️ Slower first response (model loading)
- ⚠️ Requires local compute

---

## 🎯 Recommended Model Combinations

### For Speed (Fast Responses)
```python
OLLAMA_MODELS = {
    "router": "llama3.2:1b",
    "power": "llama3.2:3b",
    "chemistry": "gemma2:2b",
    "thermal": "llama3.2:3b",
    "vision": "llama3.2:3b",
    "supervisor": "llama3.2:3b",
    "answer": "llama3.2:3b"
}
```

### For Quality (Best Intelligence)
```python
OLLAMA_MODELS = {
    "router": "llama3.2:3b",
    "power": "mistral:7b",
    "chemistry": "gemma2:9b",
    "thermal": "phi3:14b",
    "vision": "llama3.1:8b",
    "supervisor": "mixtral:8x7b",  # Best strategic thinking
    "answer": "llama3.2:3b"
}
```

### For Balance (Recommended)
```python
# Already configured! Current setup balances speed and quality
OLLAMA_MODELS = {
    "router": "llama3.2:3b",
    "power": "mistral:7b",
    "chemistry": "gemma2:2b",
    "thermal": "phi3:3.8b",
    "vision": "llama3.2:3b",
    "supervisor": "mistral:7b",
    "answer": "llama3.2:3b"
}
```

---

## 🚀 Next Steps

1. **Install Ollama:** Download from ollama.com
2. **Pull models:** Run the pull commands above
3. **Start server:** `ollama serve`
4. **Test system:** Run the verification Python script
5. **Launch dashboard:** `streamlit run app.py`
6. **Try queries:** See how each agent has unique personality!

---

## 💡 Pro Tips

1. **Leave Ollama Running:** Keep `ollama serve` terminal open
2. **First Query Slow:** Models load on first use, then cached
3. **Compare Agents:** Ask same question to different agents, see different perspectives
4. **Watch Communication:** Check `agent_messages` in result to see collaboration
5. **Tune Temperatures:** Adjust for more/less creative responses

---

## 🆘 Get Help

**Check Ollama is running:**
```bash
curl http://localhost:11434/api/tags
```

**List downloaded models:**
```bash
ollama list
```

**Test a model:**
```bash
ollama run mistral:7b "Hello, are you working?"
```

---

**Your intelligent, diverse multi-agent system is ready!** 🦙🤖

Each agent now has its own personality and reasoning style. Try it and see the difference!
