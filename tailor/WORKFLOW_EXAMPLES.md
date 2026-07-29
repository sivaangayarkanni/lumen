# 🔄 Workflow Examples & Use Cases

## Real-World Scenarios with Multi-Agent Orchestration

This document demonstrates how the Gemini multi-agent system handles different types of queries and situations.

---

## 📋 Scenario 1: Simple Single-Domain Query

### User Query
> "What's the current UV lamp power level?"

### Workflow Execution

```
User Input
    ↓
Router Agent (LLM-0) Analysis
    ↓ [Determines: Simple, single-domain, POWER_OPTIMIZER only]
    ↓
⚡ Volt (LLM-1: Power Optimizer)
    ↓ [Analyzes: power_kw, power_pct, uv_intensity_mw_cm2]
    ↓
Answer Synthesizer
    ↓
Final Response
```

### Sample Output
```
Current UV lamp power is 18.2 kW, operating at 91% capacity. UV intensity 
measures 355 mW/cm², which is within optimal curing range (300-450 mW/cm²). 
Energy efficiency is excellent - we're achieving strong polymerization with 
balanced power consumption.
```

**Execution Time:** ~1.2 seconds  
**Agents Involved:** 2 (Router, Volt, Answer)  
**Complexity:** Simple

---

## 📋 Scenario 2: Two-Domain Analysis

### User Query
> "Check power efficiency and thermal stability."

### Workflow Execution

```
User Input
    ↓
Router Agent
    ↓ [Determines: Medium complexity, needs POWER + THERMAL]
    ↓
    ├─→ ⚡ Volt (Power Analysis)
    │       ↓
    └─→ 🛡️ Aegis (Thermal Analysis)
            ↓
    Answer Synthesizer
            ↓
    Final Response
```

### Sample Output
```
POWER EFFICIENCY: Operating at 91% capacity (18.2 kW) with UV intensity at 
355 mW/cm². Efficiency is optimal for current substrate.

THERMAL STABILITY: Roller temperature at 21.3°C (target: 20.5°C) - slightly 
elevated but within safe range. UV lamp at 43.5°C - normal operating 
temperature. Chiller cooling loops functioning correctly.

RECOMMENDATION: Systems are stable. Consider slight chiller boost if roller 
temp continues rising.
```

**Execution Time:** ~2.3 seconds  
**Agents Involved:** 4 (Router, Volt, Aegis, Answer)  
**Complexity:** Medium

---

## 📋 Scenario 3: Complex Multi-Domain Emergency

### User Query
> "URGENT: UV intensity dropped to 285 mW/cm², pH at 4.65, roller temp climbing to 23.5°C, and seeing smear defects. What's happening and what do I do?"

### Workflow Execution

```
User Input (EMERGENCY)
    ↓
Router Agent
    ↓ [Determines: COMPLEX, ALL SPECIALISTS + SUPERVISOR needed]
    ↓
┌───┴────┬───────┬────────┬──────────┐
│        │       │        │          │
⚡Volt  🧪Alchemist  🛡️Aegis  👁️Argus  │
│        │       │        │          │
│ [Power] [Chemistry] [Thermal] [Vision] │
│        │       │        │          │
└────────┴───────┴────────┴──────────┘
                  ↓
        👑 Maestro (Operations Supervisor)
                  ↓
        [Synthesizes insights, prioritizes actions]
                  ↓
        Answer Synthesizer
                  ↓
        Final Response with Action Plan
```

### Sample Output
```
CRITICAL MULTI-FAULT DIAGNOSIS:

ROOT CAUSE ANALYSIS:
Multiple interconnected failures detected:

1. ⚡ POWER SYSTEM: UV intensity at 285 mW/cm² (15 mW/cm² below safe minimum)
   → Insufficient polymerization causing defects
   → Immediate power boost required

2. 🧪 CHEMISTRY: pH 4.65 (acidic spike, below 4.8 safe minimum)
   → High acidity causing ink emulsification
   → Contributing to smear defects
   → Conductivity elevated at 2350 µS/cm

3. 🛡️ THERMAL: Roller temp 23.5°C (3°C above target)
   → Thermal drift from increased friction
   → May be secondary symptom of chemistry issues

4. 👁️ VISION: Smear/tailing defects at 78% confidence
   → Direct result of low UV cure + pH imbalance

PRIORITIZED ACTION PLAN:

IMMEDIATE (Next 30 seconds):
✓ BOOST UV power to 22 kW (+5.2 kW increase)
✓ DOSE buffer solution (0.15 units) to raise pH to 5.1-5.2 target
✓ INCREASE chiller flow by 20% to cool rollers

MONITOR (Next 2 minutes):
→ Watch UV intensity rise to 350+ mW/cm²
→ Verify pH stabilization above 4.9
→ Track roller temp decline to <22°C
→ Observe defect reduction via vision system

STRATEGIC:
→ Investigate pH acid spike root cause (fountain solution contamination?)
→ Review substrate profile match
→ Consider speed reduction to 10,500 SPH if defects persist

ESTIMATED RECOVERY TIME: 3-5 minutes
SYSTEM HEALTH PROJECTION: 92.5% → 98% after interventions
```

**Execution Time:** ~4.8 seconds  
**Agents Involved:** 7 (Router, All 4 Specialists, Supervisor, Answer)  
**Complexity:** Complex

---

## 📋 Scenario 4: Strategic Consultation

### User Query
> "We're switching from coated gloss paper to metallic foil board. What adjustments should we make?"

### Workflow Execution

```
User Input
    ↓
Router Agent
    ↓ [Strategic query → Needs SUPERVISOR coordination]
    ↓
👑 Maestro (Operations Supervisor)
    ↓ [Consults substrate profiles, coordinates changes]
    ↓
    ├─→ ⚡ Volt (Power requirements)
    ├─→ 🧪 Alchemist (Chemistry adjustments)
    ├─→ 🛡️ Aegis (Thermal considerations)
    └─→ 👁️ Argus (Quality expectations)
         ↓
    Answer Synthesizer
         ↓
    Final Strategic Recommendations
```

### Sample Output
```
SUBSTRATE TRANSITION PLAN: Coated Gloss (150 gsm) → Metallic Foil (300 gsm)

REQUIRED ADJUSTMENTS:

⚡ POWER & CURING:
- Increase UV power: 18.0 kW → 23.5 kW (+30%)
- Target intensity: 360 → 440 mW/cm² (metallic needs stronger cure)
- Lamp may run hotter - monitor 45-50°C range

🧪 DAMPENING CHEMISTRY:
- Adjust pH setpoint: 5.15 → 5.25 (metallic prefers slightly alkaline)
- Maintain conductivity: 1800-2000 µS/cm (tighter tolerance)
- Reduce fountain solution flow 10% (less absorbent substrate)

🛡️ THERMAL MANAGEMENT:
- LOWER roller temp target: 20.5°C → 19.5°C (metallic sensitive to heat)
- Increase chiller capacity by 15%
- Watch for heat buildup from thicker stock

🏃 PRESS SPEED:
- Reduce speed: 12,000 → 8,500 SPH (heavier stock, longer cure dwell)
- Expect 30% throughput reduction

👁️ QUALITY EXPECTATIONS:
- Watch for: Metallic flaking, adhesion issues, cure hardness
- Vision confidence may be lower initially (reflective surface)
- Run test sheets first 500 impressions

TRANSITION CHECKLIST:
□ Load substrate profile "METALLIC_FOIL"
□ Adjust UV power to 23.5 kW
□ Set pH target to 5.25
□ Reduce roller temp to 19.5°C
□ Decrease press speed to 8,500 SPH
□ Run 100-sheet test batch
□ Monitor first 1,000 sheets closely

ESTIMATED SETUP TIME: 10-15 minutes
EXPECTED QUALITY: Excellent with proper tuning
```

**Execution Time:** ~3.5 seconds  
**Agents Involved:** 6 (Router, Supervisor, All 4 Specialists, Answer)  
**Complexity:** Complex

---

## 📋 Scenario 5: Diagnostic Investigation

### User Query
> "System health dropped from 98% to 92% over the last hour. Help me troubleshoot."

### Workflow Execution

```
User Input
    ↓
Router Agent
    ↓ [Diagnostic query → Full system scan]
    ↓
👑 Maestro (Lead Investigator)
    ↓
Parallel Agent Scan:
┌─────────┬─────────┬─────────┬─────────┐
⚡Volt    🧪Alchemist  🛡️Aegis   👁️Argus
[Power]  [Chemistry] [Thermal] [Quality]
└─────────┴─────────┴─────────┴─────────┘
         ↓
Each agent reports anomalies
         ↓
Maestro synthesizes findings
         ↓
Answer with differential diagnosis
```

### Sample Output
```
DIAGNOSTIC INVESTIGATION: 6% Health Degradation

ANOMALIES DETECTED:

🔴 CRITICAL:
• pH drifting acidic: 5.15 → 4.85 (crossed 4.9 threshold)
  → Likely cause of health drop
  → Chemistry imbalance developing

🟡 ATTENTION:
• Conductivity rising: 1800 → 2150 µS/cm
  → Fountain solution concentration increasing
  → Related to pH issue
• Roller temp +1.8°C higher than baseline
  → May be compensating for chemistry issues

🟢 STABLE:
• UV power: 18.2 kW (unchanged)
• UV intensity: 355 mW/cm² (optimal)
• Press speed: 12,000 SPH (nominal)
• No vision defects detected

PROBABLE ROOT CAUSE:
Dampening solution chemistry drift, likely from:
1. Insufficient buffer concentration
2. Excess fountain concentrate dosing
3. Evaporation concentrating solution
4. Contamination from ink back-flow

CORRECTIVE ACTIONS:
1. IMMEDIATE: Dose 0.2 units buffer to raise pH to 5.1
2. SHORT-TERM: Flush 15% fresh RO water to reduce conductivity
3. MONITOR: Track pH every 2 minutes for stability
4. INVESTIGATE: Check fountain solution reservoir levels & mixing

HEALTH RECOVERY PROJECTION:
92% → 95% in 5 minutes → 98% in 15 minutes

PREVENTION:
• Enable automated pH stabilization (Agent Alchemist control)
• Set conductivity alert at 2100 µS/cm
• Increase fountain solution monitoring frequency
```

**Execution Time:** ~3.2 seconds  
**Agents Involved:** 6 (Router, All Specialists, Supervisor, Answer)  
**Complexity:** Complex

---

## 📋 Scenario 6: Preventive Maintenance Query

### User Query
> "What should I check during tonight's maintenance shutdown?"

### Workflow Execution

```
User Input
    ↓
Router Agent
    ↓ [Maintenance query → Strategic planning]
    ↓
👑 Maestro (Maintenance Coordinator)
    ↓
Consults all domain specialists
    ↓
Answer with comprehensive checklist
```

### Sample Output
```
PREVENTIVE MAINTENANCE CHECKLIST

Based on current operating data (18.2 kW power, 12K SPH, 450 hours since last PM):

⚡ UV CURING SYSTEM:
□ Inspect UV lamp reflectors for buildup (clean if needed)
□ Check lamp housing cooling fins
□ Verify power supply connections
□ Measure lamp output with radiometer (should be 350+ mW/cm²)
□ Inspect lamp cooling air filters

🧪 DAMPENING SYSTEM:
□ Drain and replace fountain solution (pH 4.85 is trending acidic)
□ Clean fountain solution tank and filters
□ Calibrate pH and conductivity sensors
□ Inspect dampening rollers for glazing
□ Check fountain roller bearings

🛡️ THERMAL MANAGEMENT:
□ Inspect chiller coolant level and condition
□ Clean chiller heat exchanger fins
□ Check roller cooling passages for blockage
□ Verify temperature sensor calibration
□ Test chiller pump flow rate

👁️ VISION SYSTEM:
□ Clean camera lenses (no fingerprints/dust)
□ Verify camera focus and alignment
□ Test strobe light synchronization
□ Calibrate color reference standards
□ Check defect detection sensitivity

🔧 GENERAL MECHANICAL:
□ Inspect all roller bearings for play
□ Check chain/belt tensions
□ Lubricate per manufacturer specs
□ Inspect sheet transfer grippers
□ Verify press speed calibration

📊 RECOMMENDED TESTS POST-MAINTENANCE:
□ Run 50-sheet test batch at 10K SPH
□ Verify UV intensity >340 mW/cm²
□ Confirm pH 5.0-5.2, conductivity <1900 µS/cm
□ Check system health reaches 98%+

ESTIMATED MAINTENANCE WINDOW: 2.5 hours
PARTS TO HAVE READY: Fountain solution, filters, lamp cleaning supplies
```

**Execution Time:** ~2.8 seconds  
**Agents Involved:** 3 (Router, Supervisor, Answer)  
**Complexity:** Medium

---

## 🎯 Query Complexity Classification

### Simple Queries (1-2 agents, <2s)
- "What's the current power level?"
- "Is pH within range?"
- "What's the roller temperature?"
- "Show me press speed"

### Medium Queries (2-4 agents, 2-3s)
- "Check power and thermal stability"
- "Analyze chemistry and quality"
- "Compare current vs target parameters"
- "Recommend chemistry adjustments"

### Complex Queries (5+ agents, 3-5s)
- Emergency multi-fault scenarios
- Complete system diagnostics
- Strategic operational planning
- Substrate transition planning
- Preventive maintenance scheduling

---

## 💡 Pro Tips for Effective Agent Queries

### 1. Be Specific About Domain
**Good:** "What's causing our pH to drift acidic?"  
**Better:** "pH dropped from 5.2 to 4.9 in 20 minutes. Conductivity stable. What's happening?"

### 2. Provide Context for Better Analysis
**Good:** "Check system health"  
**Better:** "System health dropped 6% over the last hour. Run full diagnostic."

### 3. Use Clear Intent
**Good:** "UV stuff"  
**Better:** "Analyze UV curing performance and recommend power adjustments"

### 4. Leverage Agent Expertise
**Good:** "Fix the press"  
**Better:** "Maestro, coordinate all agents to identify and fix multi-parameter issues"

### 5. Ask Follow-up Questions
- First query: "What's our energy efficiency?"
- Follow-up: "How can we improve it without affecting quality?"

---

## 📈 Workflow Performance Benchmarks

| Scenario Type | Agents | Avg Time | Tokens | Cost (est.) |
|---------------|--------|----------|--------|-------------|
| Simple Single | 2-3 | 1.2s | ~600 | $0.0001 |
| Medium Dual | 3-4 | 2.3s | ~1200 | $0.0002 |
| Complex Multi | 5-7 | 4.2s | ~2800 | $0.0005 |
| Strategic Plan | 4-6 | 3.5s | ~2200 | $0.0004 |

*Based on Gemini 1.5 Flash pricing*

---

**Want to try these examples?**

Run the test script:
```bash
python test_gemini_agents.py
```

Or use the Streamlit dashboard:
```bash
streamlit run app.py
```

Navigate to the "Interactive AI Agent Chat" tab and try these queries!
