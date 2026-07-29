# 🦙 Ollama Quick Start: 3 Steps to Intelligent Agents

## What's New?

Your agents now use **Ollama** with **different LLM models** for each agent:
- ⚡ **Volt** uses **Mistral 7B** (analytical engineer)
- 🧪 **Alchemist** uses **Gemma2 2B** (precise chemist)
- 🛡️ **Aegis** uses **Phi3 3.8B** (safety guardian)
- 👁️ **Argus** uses **Llama3.2 3B** (quality inspector)
- 👑 **Maestro** uses **Mistral 7B** (strategic supervisor)

**Result:** Each agent has **unique personality and reasoning style!**

---

## 🚀 Setup (5 Minutes)

### Step 1: Install Ollama

**Download here:** https://ollama.com/download

- **Windows:** Run installer
- **Mac:** `brew install ollama`
- **Linux:** `curl -fsSL https://ollama.com/install.sh | sh`

### Step 2: Download Models

Open terminal and run:

```bash
ollama pull llama3.2:3b
ollama pull mistral:7b
ollama pull gemma2:2b
ollama pull phi3:3.8b
```

**This downloads ~10GB total. Takes 5-10 minutes on good internet.**

### Step 3: Start Ollama

```bash
ollama serve
```

**Keep this terminal open!** Agents need the server running.

---

## ✅ Test It Works

```bash
python test_ollama_agents.py
```

You'll see:
- Each agent responding with unique personality
- Agents communicating with each other
- Intelligent routing to right specialists
- Agent memory across conversations

---

## 🎮 Try It Now

### Single Agent Chat

```python
from simulator import generate_agent_response

telemetry = {
    "power_kw": 18.2,
    "uv_intensity_mw_cm2": 355.0,
    "ph": 5.12,
    "system_health_pct": 95.5,
    # ... more data
}

# Ask Volt (uses Mistral - analytical)
response = generate_agent_response(
    "volt",
    "How can I improve energy efficiency?",
    telemetry
)
print(response)
```

### Multi-Agent Workflow

```python
from simulator import query_agents

result = query_agents(
    "We have low UV intensity and acidic pH. Help!",
    telemetry
)

# Router automatically sends to Volt + Alchemist + Maestro
# Each uses different model, gives unique perspective
print(result['final_answer'])
```

### Launch Dashboard

```bash
streamlit run app.py
```

**Go to Tab 2: Interactive AI Agent Chat** and try:
- Single Agent Mode: Talk to Volt, Alchemist, etc.
- Parallel Workflow Mode: All agents collaborate

---

## 🤖 Agent Personality Differences

### Ask All Agents Same Question

**Query:** "UV intensity is at 285 mW/cm². What should we do?"

**⚡ Volt (Mistral 7B - Analytical):**
```
Current UV intensity at 285 mW/cm² is 15 mW/cm² below safe minimum (300 mW/cm²).

Analysis:
- Power draw: 16.8 kW (84% capacity)
- Intensity deficit: 15 mW/cm² (5% below spec)
- Polymerization risk: MODERATE

Recommendation:
Increase UV power to 19.5 kW (+2.7 kW boost)
Expected intensity: 320 mW/cm²
Energy efficiency: Acceptable trade-off for proper cure
```

**🧪 Alchemist (Gemma2 2B - Precise Chemistry):**
```
UV intensity below optimal. Before adjusting power, check pH balance.

Current pH: 4.65 (acidic)
This affects ink cure chemistry.

Low UV + acidic pH = incomplete polymerization
→ Can cause smearing and poor adhesion

Recommend:
1. Buffer pH to 5.0-5.2 first
2. Then reassess UV needs
3. Chemistry balance affects cure efficiency
```

**🛡️ Aegis (Phi3 3.8B - Safety-focused):**
```
UV intensity at 285 mW/cm² - below safe operating minimum.

Safety Impact:
- Insufficient cure = wet ink risks
- Potential smearing hazards
- Quality degradation

Thermal Status:
- Lamp temp: 48.2°C (normal)
- Roller temp: 23.5°C (slightly elevated)

Safe Response:
Increase power gradually to avoid thermal shock
Monitor lamp temperature <55°C during boost
```

**See the difference?** Each agent brings unique expertise!

---

## 💡 Key Advantages

### vs. Gemini (Old System)

| Feature | Gemini | Ollama |
|---------|--------|--------|
| Agent Diversity | ❌ All similar | ✅ Each unique |
| Personality | ❌ Generic | ✅ Distinct styles |
| Communication | ❌ No memory | ✅ Agents collaborate |
| Cost | ❌ API fees | ✅ Free |
| Internet | ❌ Required | ✅ Works offline |
| Intelligence | ⚠️ Good | ✅ More diverse insights |

---

## 🔧 Configuration

### Models Used (Default)

```python
# simulator/config.py

OLLAMA_MODELS = {
    "router": "llama3.2:3b",      # Fast routing
    "power": "mistral:7b",         # Analytical
    "chemistry": "gemma2:2b",      # Precise
    "thermal": "phi3:3.8b",        # Safety-focused
    "vision": "llama3.2:3b",       # Pattern recognition
    "supervisor": "mistral:7b",    # Strategic
    "answer": "llama3.2:3b"        # Clear communication
}
```

### Want Faster? Use Smaller Models

```python
# All 3B or smaller = much faster
OLLAMA_MODELS = {
    "router": "llama3.2:1b",       # Smallest!
    "power": "llama3.2:3b",
    "chemistry": "gemma2:2b",
    "thermal": "llama3.2:3b",
    "vision": "llama3.2:3b",
    "supervisor": "llama3.2:3b",
    "answer": "llama3.2:3b"
}
```

Then pull:
```bash
ollama pull llama3.2:1b
```

---

## 🐛 Troubleshooting

### "Cannot connect to Ollama"

**Fix:**
```bash
# Start the server
ollama serve
```
Leave this running!

### "Model not found"

**Fix:**
```bash
# Pull the model
ollama pull mistral:7b
```

### Slow responses?

**Causes:**
- First query loads models (slow first time)
- Large models (mistral 7B) need more compute
- CPU vs GPU performance

**Fixes:**
1. Use smaller models (see above)
2. First response always slower, then cached
3. Enable GPU if you have NVIDIA card (automatic)

---

## 📊 Model Sizes

| Model | Size | Speed | Quality |
|-------|------|-------|---------|
| llama3.2:1b | 1.3 GB | ⚡⚡⚡ | ⭐⭐ |
| gemma2:2b | 1.6 GB | ⚡⚡⚡ | ⭐⭐⭐ |
| llama3.2:3b | 2.0 GB | ⚡⚡ | ⭐⭐⭐⭐ |
| phi3:3.8b | 2.3 GB | ⚡⚡ | ⭐⭐⭐⭐ |
| mistral:7b | 4.1 GB | ⚡ | ⭐⭐⭐⭐⭐ |

**Recommended:** Current setup (mix of sizes) balances speed and quality

---

## 🎯 Next Steps

1. ✅ Ollama installed and running
2. ✅ Models downloaded
3. ✅ Test script passed
4. 🎮 **Try the dashboard:** `streamlit run app.py`
5. 💬 **Chat with agents:** See unique personalities
6. 🔬 **Ask same question to different agents:** Compare responses
7. 📊 **Watch agent communication:** See collaboration

---

## 🆘 Need Help?

**Check Ollama status:**
```bash
curl http://localhost:11434/api/tags
```

**List models:**
```bash
ollama list
```

**Test a model:**
```bash
ollama run mistral:7b "Hello!"
```

**More details:** See `OLLAMA_SETUP.md`

---

**Your intelligent multi-agent system with diverse personalities is ready!** 🦙🤖

Try it and see how each agent brings unique insights!
