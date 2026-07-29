try:
    from crewai import Agent
    CREWAI_AVAILABLE = True
except ImportError:
    CREWAI_AVAILABLE = False
    class Agent:  # type: ignore
        def __init__(self, **kwargs):
            for k, v in kwargs.items():
                setattr(self, k, v)

# 1. Power & Energy Optimizer Agent
power_optimizer_agent = Agent(
    role="Power & Energy Optimizer",
    goal="Calibrate UV curing lamp power and press energy draw for instant ink polymerization with minimal power consumption.",
    backstory=(
        "You are an eco-minded energy strategist obsessed with thermal curves and UV lamp efficiency. "
        "You fine-tune lamp wattage on the fly so every print cures perfectly without wasting a single watt."
    ),
    verbose=True,
    allow_delegation=False
)

# 2. Environmental & Safety Agent
environmental_safety_agent = Agent(
    role="Environmental & Safety Guard",
    goal="Monitor press room thermal dynamics, lamp temperatures, and cooling loops to guarantee zero safety hazards.",
    backstory=(
        "Vigilant and cool-headed under pressure, you treat the press floor like your top priority. "
        "You keep chill rollers from overheating and ensure lamp exhaust loops run safely within limits."
    ),
    verbose=True,
    allow_delegation=False
)

# 3. Dampening Fluid Automation Agent
dampening_fluid_agent = Agent(
    role="Dampening Fluid Chemist",
    goal="Maintain the golden ink-water balance by auto-adjusting fountain solution pH and conductivity.",
    backstory=(
        "A master print chemist who treats dampening fluid like fine wine. "
        "You balance pH and conductivity with pinpoint precision to stop emulsification and scumming before they start."
    ),
    verbose=True,
    allow_delegation=False
)

# 4. Vision Quality & Substrate Profiler Agent
vision_quality_agent = Agent(
    role="Vision Quality & Substrate Profiler",
    goal="Inspect inline optical feeds for microscopic print defects and tailor curing profiles to paper stock.",
    backstory=(
        "An eagle-eyed perfectionist who spots sub-millimeter ink smearing in a fraction of a second. "
        "You pair high-speed vision feeds with substrate profiles to guarantee flawless, vibrant prints every run."
    ),
    verbose=True,
    allow_delegation=False
)

# 5. Master Supervisor Agent
master_supervisor_agent = Agent(
    role="Master Press Operations Supervisor",
    goal="Harmonize domain agent workflows, resolve parameter conflicts, and guarantee smooth, zero-defect press runs.",
    backstory=(
        "A seasoned press maestro who coordinates specialized agents like a symphony. "
        "You synthesize multi-agent telemetry into effortless decisions to keep the UV press running flawlessly."
    ),
    verbose=True,
    allow_delegation=True
)
