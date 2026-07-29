# ⚡ Quick Start: Get Running in 5 Minutes

## 🎯 What You're Building

A **6-LLM multi-agent system** where specialized AI agents work together to monitor, analyze, and optimize a UV printing press in real-time.

**Your Gemini API Key:** `AIzaSyAQ.Ab8RN6I8MKL8UqF9Btr0Syrx9OvftEmMoyfhEoxSa53EqQHe3Q`

---

## 📦 Step 1: Install (60 seconds)

```bash
cd "c:\Users\Sivaangayarkanni S\tailor"
pip install -r requirements.txt
```

Expected output:
```
Successfully installed google-generativeai-0.3.0 ...
```

---

## ✅ Step 2: Test (30 seconds)

```bash
python test_gemini_agents.py
```

You should see:
```
🤖 GEMINI MULTI-AGENT ORCHESTRATION SYSTEM - TEST SUITE
========================================================================
TEST 1: INDIVIDUAL AGENT CONVERSATIONS
⚡ Volt (Power & Energy Optimizer)
...
✅ ALL TESTS COMPLETED SUCCESSFULLY
```

---

## 🚀 Step 3: Launch Dashboard (10 seconds)

```bash
streamlit run app.py
```

Browser opens automatically to `http://localhost:8501`

---

## 🎮 Step 4: Try It Out!

### On the Dashboard:

1. **Tab 1: Live Press Monitor**
   - See 5 AI agent avatars with thought bubbles
   - Watch live telemetry graphs update
   - Click "⚡ UV Power Drop" to inject a fault
   - Watch agents automatically respond!

2. **Tab 2: Interactive Chat**
   - Select "Single Agent Chat"
   - Choose "⚡ Volt" from dropdown
   - Type: "What's our energy efficiency?"
   - Press Enter and watch the AI respond!

3. **Try Parallel Workflow:**
   - Switch to "Parallel Dify Workflow"
   - Type: "Give me a complete system health check"
   - See workflow path: Router → Specialists → Answer

---

## 💻 Use from Python

```python
from simulator import query_agents

# Sample telemetry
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

# Ask the agents
result = query_agents(
    "What's our current system status?",
    telemetry
)

print(result['final_answer'])
```

---

## 🤖 Meet Your Agents

### ⚡ Volt (LLM-1)
**Expert in:** UV power, energy efficiency, curing intensity  
**Ask about:** Power consumption, UV intensity, energy optimization

### 🧪 Alchemist (LLM-2)
**Expert in:** pH balance, conductivity, ink-water chemistry  
**Ask about:** Dampening solution, chemical dosing, emulsification

### 🛡️ Aegis (LLM-3)
**Expert in:** Temperature control, cooling systems, safety  
**Ask about:** Roller temp, thermal stability, chiller performance

### 👁️ Argus (LLM-4)
**Expert in:** Print quality, defect detection, vision inspection  
**Ask about:** Defects, quality issues, substrate compatibility

### 👑 Maestro (LLM-5)
**Expert in:** System coordination, strategic guidance  
**Ask about:** Overall health, multi-parameter issues, strategic decisions

---

## 📝 Example Queries to Try

### Simple Queries (1-2 seconds)
- "What's the UV power level?"
- "Is pH within safe range?"
- "Check roller temperature"

### Medium Queries (2-3 seconds)
- "Analyze power efficiency and thermal stability"
- "What chemistry adjustments do I need?"
- "Compare current vs target parameters"

### Complex Queries (3-5 seconds)
- "Complete system diagnostic with recommendations"
- "Multiple faults detected - help me troubleshoot"
- "Plan substrate change from gloss to metallic"

---

## 🎨 Dashboard Features

### Live Agent Avatars
Each agent shows:
- Current state (MONITORING / OPTIMIZING / ALERT)
- Real-time thought bubble
- Action count
- Visual status indicator

### Interactive Controls
- **Substrate Selector:** Switch between paper types
- **Speed Slider:** Adjust press speed 4K-16K SPH
- **Fault Injection:** Test emergency scenarios
- **Agent Tuning:** Adjust thresholds and sensitivities

### Real-Time Charts
- UV intensity & power trends
- pH & conductivity dynamics
- Agent intervention log stream

---

## 🔧 Common Tasks

### Change Substrate Profile
```python
from simulator import MultiAgentSystem

mas = MultiAgentSystem()
mas.simulator.set_substrate_profile("METALLIC_FOIL")
```

### Inject a Fault
```python
from simulator import UVPressSimulator, FaultType

simulator = UVPressSimulator()
simulator.inject_fault(
    FaultType.PH_ACID_SPIKE,
    severity=1.5,
    duration_sec=30.0
)
```

### Chat with Single Agent
```python
from simulator import generate_agent_response

response = generate_agent_response(
    agent_id="volt",
    user_message="How can I improve energy efficiency?",
    telemetry_data=telemetry
)
print(response)
```

### Run Full Workflow
```python
from simulator import run_parallel_agent_workflow

result = run_parallel_agent_workflow(
    "Emergency: Multiple parameter deviations detected",
    telemetry
)

print(f"Workflow: {' → '.join(result['workflow_path'])}")
print(f"Decision: {result['decision']}")
```

---

## 🐛 Troubleshooting

### "Module not found: google.generativeai"
```bash
pip install google-generativeai --upgrade
```

### "API key invalid"
Check `simulator/config.py` line 8:
```python
GEMINI_API_KEY = "AIzaSyAQ.Ab8RN6I8MKL8UqF9Btr0Syrx9OvftEmMoyfhEoxSa53EqQHe3Q"
```

### "Streamlit not found"
```bash
pip install streamlit
```

### Dashboard won't load
```bash
streamlit run app.py --server.port 8502
```

---

## 📚 Next Steps

### Learn More
- **[README.md](README.md)** - Complete feature overview
- **[GEMINI_ARCHITECTURE.md](GEMINI_ARCHITECTURE.md)** - Deep dive into architecture
- **[WORKFLOW_EXAMPLES.md](WORKFLOW_EXAMPLES.md)** - Real-world scenarios
- **[INTEGRATION_GUIDE.md](INTEGRATION_GUIDE.md)** - Embed in your apps

### Experiment
1. Try different fault scenarios
2. Switch between substrate profiles
3. Adjust agent tuning parameters
4. Monitor agent decision-making

### Integrate
- Add REST API endpoint to your app
- Embed chat widget in web interface
- Connect to Slack/Discord bot
- Build custom dashboards

---

## 🎯 5-Minute Checklist

- [ ] Installed dependencies
- [ ] Ran test suite successfully
- [ ] Launched Streamlit dashboard
- [ ] Saw 5 AI agent avatars
- [ ] Injected a fault and watched agents respond
- [ ] Chatted with Volt about power
- [ ] Ran parallel workflow
- [ ] Got a complete health analysis

**All checked?** 🎉 **You're ready to build!**

---

## 💡 Pro Tips

1. **Start Simple:** Test with single agents before complex workflows
2. **Watch the Logs:** Agent intervention log shows real-time decisions
3. **Inject Faults:** Best way to see agents in action
4. **Try Quick Prompts:** Use buttons in chat tab for instant examples
5. **Tune Agents:** Sidebar controls let you adjust behavior

---

## 🆘 Need Help?

1. Run test suite: `python test_gemini_agents.py`
2. Check logs in console output
3. Review documentation files
4. Verify API key is correct

---

## 📊 System Status Check

```python
# Quick health check
from simulator import get_orchestrator

orchestrator = get_orchestrator()
stats = orchestrator.get_statistics()

print(f"Router: {stats['router_calls']} calls")
print(f"Total workflows: {stats['total_executions']}")
for agent, data in stats['agent_stats'].items():
    print(f"{agent}: {data['executions']} executions")
```

---

<div align="center">

**🚀 You're all set! Start exploring your multi-agent system!**

[Full Documentation](#-next-steps) • [Examples](WORKFLOW_EXAMPLES.md) • [Architecture](GEMINI_ARCHITECTURE.md)

</div>
