# 🚀 Setup Guide: Gemini Multi-Agent System

## Prerequisites

- Python 3.9 or higher
- Google Gemini API Key
- Internet connection for API calls

## 📦 Installation Steps

### 1. Install Dependencies

```bash
# Navigate to project directory
cd c:\Users\Sivaangayarkanni S\tailor

# Install all required packages
pip install -r requirements.txt
```

**Key Packages:**
- `google-generativeai` - Gemini AI SDK
- `fastapi` - REST API framework
- `streamlit` - Web dashboard
- `crewai` - Multi-agent framework (optional)
- `plotly` - Data visualization

### 2. Configure Gemini API Key

Your API key has been pre-configured in `simulator/config.py`:

```python
GEMINI_API_KEY = "AIzaSyAQ.Ab8RN6I8MKL8UqF9Btr0Syrx9OvftEmMoyfhEoxSa53EqQHe3Q"
```

**Alternative: Use Environment Variable** (Recommended for production)

```bash
# Windows CMD
set GEMINI_API_KEY=your-api-key-here

# Windows PowerShell
$env:GEMINI_API_KEY="your-api-key-here"

# Linux/Mac
export GEMINI_API_KEY="your-api-key-here"
```

Then update `config.py`:
```python
import os
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "default-fallback-key")
```

### 3. Verify Installation

Run the test suite to verify everything works:

```bash
python test_gemini_agents.py
```

Expected output:
```
🤖 GEMINI MULTI-AGENT ORCHESTRATION SYSTEM - TEST SUITE
========================================================================

TEST 1: INDIVIDUAL AGENT CONVERSATIONS
⚡ Volt (Power & Energy Optimizer)
Query: Our UV intensity is at 285 mW/cm². What should we do?
Response: [Agent response with power recommendations]
...

✅ ALL TESTS COMPLETED SUCCESSFULLY
```

## 🎮 Running the Applications

### Option 1: Streamlit Web Dashboard (Recommended)

```bash
streamlit run app.py
```

**Features:**
- Live telemetry monitoring with animated graphs
- 5 AI agent avatars with real-time thought streams
- Interactive chat with individual agents
- Parallel Dify-style workflow execution
- Fault injection controls
- Substrate profile selection

**Access:** Open browser to `http://localhost:8501`

---

### Option 2: FastAPI REST Server

```bash
python main.py
```

**Features:**
- RESTful API endpoints
- WebSocket telemetry streaming
- Static web frontend
- Swagger documentation

**Access:** 
- API: `http://localhost:8000`
- Swagger Docs: `http://localhost:8000/docs`
- Frontend: `http://localhost:8000/static/index.html`

---

## 🧪 Testing the Agents

### Quick Test Examples

#### 1. Test Single Agent Chat
```python
from simulator import generate_agent_response

telemetry = {
    "system_health_pct": 95.5,
    "power_kw": 18.2,
    "uv_intensity_mw_cm2": 355.0,
    "ph": 5.12,
    # ... other parameters
}

response = generate_agent_response(
    agent_id="volt",
    user_message="What's our energy efficiency?",
    telemetry_data=telemetry
)

print(response)
```

#### 2. Test Full Multi-Agent Workflow
```python
from simulator import query_agents

result = query_agents(
    user_query="Give me a complete system health analysis",
    telemetry_data=telemetry
)

print(f"Workflow: {result['workflow_path']}")
print(f"Answer: {result['final_answer']}")
```

#### 3. Test Parallel Workflow
```python
from simulator import run_parallel_agent_workflow

result = run_parallel_agent_workflow(
    user_query="Check all parameters",
    telemetry_data=telemetry
)

print(f"Path: {' → '.join(result['workflow_path'])}")
print(result['decision'])
```

---

## 📊 Streamlit Dashboard Guide

### Tab 1: Live Press Monitor & Avatars

**Features:**
- **5 AI Agent Avatars**: Real-time status, thought bubbles, action counts
- **Live Telemetry Gauges**: Power, UV intensity, pH, conductivity, temperature
- **Animated Charts**: UV curing dynamics and chemistry trends
- **Agent Log Stream**: Real-time interventions and actions
- **Workflow Diagram**: Visual pipeline representation

**Controls:**
- Substrate profile selector (Coated Gloss, Metallic Foil, etc.)
- Press speed slider (4,000 - 16,000 SPH)
- Agent tuning panels (Volt, Alchemist, Aegis, Argus, Maestro)
- Fault injection buttons
- CrewAI execution trigger

### Tab 2: Interactive AI Agent Chat

**Two Modes:**

1. **Single Agent Chat**
   - Select individual agent (Volt, Alchemist, Aegis, Argus, Maestro)
   - Direct conversation with specialist
   - Context-aware responses using live telemetry
   - Quick prompt buttons

2. **Parallel Dify Workflow**
   - Full multi-agent orchestration
   - Intelligent routing
   - Workflow path visualization
   - Synthesized final answer

**Usage Tips:**
- Use single agent mode for specific domain questions
- Use parallel workflow for comprehensive analysis
- Try quick prompts to explore capabilities

### Tab 3: Embedded Udify Chatbot

External chatbot integration for extended functionality.

---

## 🔧 Configuration Options

### Gemini Model Settings (`simulator/config.py`)

```python
GEMINI_MODEL = "gemini-1.5-flash"  # Options: gemini-1.5-flash, gemini-1.5-pro
GEMINI_TEMPERATURE = 0.7           # 0.0 (deterministic) to 1.0 (creative)
GEMINI_MAX_TOKENS = 1024           # Response length limit
```

**Model Selection:**
- `gemini-1.5-flash`: Fast, cost-effective (recommended)
- `gemini-1.5-pro`: More capable, higher cost

**Temperature Guide:**
- 0.0-0.3: Precise, deterministic (router, safety agents)
- 0.4-0.7: Balanced (most agents)
- 0.8-1.0: Creative, exploratory (supervisor agent)

### Press Configuration (`simulator/config.py`)

Modify operational limits:
```python
PRESS_CONFIG = {
    "uv_curing": {
        "target_power_kw": 18.0,
        "max_power_kw": 25.0,
        "target_intensity_mw_cm2": 360.0,
        # ...
    },
    "dampening_solution": {
        "target_ph": 5.15,
        "min_safe_ph": 4.80,
        "max_safe_ph": 5.50,
        # ...
    },
    # ...
}
```

### Substrate Profiles

Add custom substrate profiles in `SUBSTRATE_PROFILES`:
```python
"CUSTOM_SUBSTRATE": {
    "name": "Custom Paper (200 gsm)",
    "target_power_kw": 20.0,
    "target_intensity_mw_cm2": 380.0,
    "recommended_speed_sph": 11000,
    "target_ph": 5.20,
    "target_roller_temp_c": 21.0,
}
```

---

## 🐛 Troubleshooting

### Issue: API Key Error

**Error:** `google.auth.exceptions.DefaultCredentialsError`

**Solution:**
1. Verify API key in `simulator/config.py`
2. Check API key is valid at https://makersuite.google.com/app/apikey
3. Ensure internet connection is active

### Issue: Module Import Error

**Error:** `ModuleNotFoundError: No module named 'google.generativeai'`

**Solution:**
```bash
pip install google-generativeai --upgrade
```

### Issue: Streamlit Not Found

**Error:** `streamlit: command not found`

**Solution:**
```bash
pip install streamlit
# or
python -m pip install streamlit
```

### Issue: Slow Response Times

**Possible Causes:**
- Network latency
- High API load
- Complex queries requiring multiple agents

**Solutions:**
1. Switch to `gemini-1.5-flash` model for faster responses
2. Reduce `GEMINI_MAX_TOKENS` for shorter responses
3. Use single agent mode instead of parallel workflow for simple queries

### Issue: Rate Limiting

**Error:** `429 Too Many Requests`

**Solution:**
1. Add delays between API calls
2. Implement request caching
3. Upgrade to higher API tier if needed

---

## 📈 Performance Optimization

### 1. Response Time Optimization

```python
# Use flash model for speed
GEMINI_MODEL = "gemini-1.5-flash"

# Reduce token limits
GEMINI_MAX_TOKENS = 512  # Instead of 1024

# Lower temperature for faster generation
GEMINI_TEMPERATURE = 0.5
```

### 2. Cost Optimization

- Use flash model (10x cheaper than pro)
- Implement response caching for repeated queries
- Set appropriate token limits
- Use single agents when possible instead of full workflow

### 3. Quality Optimization

```python
# Use pro model for complex reasoning
GEMINI_MODEL = "gemini-1.5-pro"

# Increase tokens for detailed responses
GEMINI_MAX_TOKENS = 2048

# Higher temperature for creative problem-solving
GEMINI_TEMPERATURE = 0.8
```

---

## 🔐 Security Best Practices

1. **Never commit API keys to version control**
   ```bash
   # Add to .gitignore
   simulator/config.py
   .env
   ```

2. **Use environment variables in production**
   ```python
   import os
   GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
   if not GEMINI_API_KEY:
       raise ValueError("GEMINI_API_KEY not set")
   ```

3. **Implement rate limiting**
   ```python
   import time
   time.sleep(0.5)  # 2 requests per second
   ```

4. **Validate user inputs**
   ```python
   def sanitize_query(query: str) -> str:
       # Remove potentially harmful content
       return query.strip()[:500]  # Limit length
   ```

---

## 📚 Additional Resources

- **Gemini API Docs:** https://ai.google.dev/docs
- **Architecture Guide:** See `GEMINI_ARCHITECTURE.md`
- **Test Suite:** Run `python test_gemini_agents.py`
- **Example Scripts:** Check `simulator/agent_chat.py` for usage examples

---

## 🆘 Getting Help

If you encounter issues:

1. Check the test suite output: `python test_gemini_agents.py`
2. Review error logs in console
3. Verify API key is valid
4. Check internet connectivity
5. Ensure all dependencies are installed: `pip list`

---

## ✅ Quick Start Checklist

- [ ] Python 3.9+ installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Gemini API key configured
- [ ] Test suite runs successfully
- [ ] Streamlit dashboard launches
- [ ] Agent responses working correctly

---

**Version:** 1.0.0  
**Last Updated:** 2024  
**Support:** Check documentation and test scripts for troubleshooting
