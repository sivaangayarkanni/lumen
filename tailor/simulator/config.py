"""
Operational Configuration & Engineering Bounds for Offset UV Press Simulation
"""

from typing import Dict, Any
import os

# Ollama LLM Configuration
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

# Different models for different agent personalities
# NOTE: Using llama3.2:3b for all agents initially (it's already downloaded)
# Run setup_ollama_models.bat to download other models for unique personalities
OLLAMA_MODELS = {
    "router": "llama3.2:3b",           # Fast, accurate routing
    "power": "llama3.2:3b",            # Analytical, precise (use mistral:7b when available)
    "chemistry": "llama3.2:3b",        # Detail-oriented (use gemma2:2b when available)
    "thermal": "llama3.2:3b",          # Safety-focused (use phi3:3.8b when available)
    "vision": "llama3.2:3b",           # Pattern recognition
    "supervisor": "llama3.2:3b",       # Strategic thinking (use mistral:7b when available)
    "answer": "llama3.2:3b"            # Clear communication
}

# After downloading more models, uncomment this for better diversity:
# OLLAMA_MODELS = {
#     "router": "llama3.2:3b",
#     "power": "mistral:7b",
#     "chemistry": "gemma2:2b",
#     "thermal": "phi3:3.8b",
#     "vision": "llama3.2:3b",
#     "supervisor": "mistral:7b",
#     "answer": "llama3.2:3b"
# }

# Fallback to single model if others not available
DEFAULT_OLLAMA_MODEL = "llama3.2:3b"

# Temperature settings per agent (personality tuning)
AGENT_TEMPERATURES = {
    "router": 0.3,      # Deterministic routing
    "power": 0.7,       # Balanced analysis
    "chemistry": 0.6,   # Precise calculations
    "thermal": 0.5,     # Conservative safety
    "vision": 0.8,      # Creative defect analysis
    "supervisor": 0.9,  # Strategic creativity
    "answer": 0.6       # Clear but flexible
}

PRESS_CONFIG: Dict[str, Any] = {
    "press_info": {
        "name": "Lumen Speedmaster UV-6",
        "model": "UV-Offset-740-4P",
        "units": 4,  # 4-color process
        "nominal_speed_sph": 12000,  # Sheets Per Hour
        "max_speed_sph": 16000,
        "min_speed_sph": 4000,
    },
    "uv_curing": {
        "target_power_kw": 18.0,
        "max_power_kw": 25.0,
        "min_power_kw": 8.0,
        "target_intensity_mw_cm2": 360.0,
        "min_safe_intensity_mw_cm2": 300.0,
        "intensity_per_kw": 20.0,  # 18 kW -> ~360 mW/cm2
        "target_lamp_temp_c": 42.0,
        "max_lamp_temp_c": 65.0,
        "lamp_cooling_coeff": 0.85,
    },
    "dampening_solution": {
        "target_ph": 5.15,
        "min_safe_ph": 4.80,
        "max_safe_ph": 5.50,
        "ph_noise_std": 0.02,
        "target_conductivity_us_cm": 1800.0,
        "min_safe_conductivity_us_cm": 1400.0,
        "max_safe_conductivity_us_cm": 2200.0,
        "cond_noise_std": 8.0,
        "target_solution_temp_c": 11.5,
        "max_solution_temp_c": 15.0,
    },
    "thermal_roller": {
        "target_roller_temp_c": 20.5,
        "max_safe_roller_temp_c": 26.0,
        "ambient_temp_c": 22.0,
        "heat_gen_factor_per_sph": 0.0005,
    },
    "vision_quality": {
        "defect_check_interval_sec": 1.0,
        "confidence_threshold": 0.85,
    }
}

SUBSTRATE_PROFILES = {
    "COATED_GLOSS": {
        "name": "Coated Gloss Paper (150 gsm)",
        "target_power_kw": 18.0,
        "target_intensity_mw_cm2": 360.0,
        "recommended_speed_sph": 12000,
        "target_ph": 5.15,
        "target_roller_temp_c": 20.5,
    },
    "UNCOATED_OFFSET": {
        "name": "Uncoated Offset Stock (100 gsm)",
        "target_power_kw": 21.0,
        "target_intensity_mw_cm2": 400.0,
        "recommended_speed_sph": 10000,
        "target_ph": 5.00,
        "target_roller_temp_c": 21.0,
    },
    "METALLIC_FOIL": {
        "name": "Metallic Foil Board (300 gsm)",
        "target_power_kw": 23.5,
        "target_intensity_mw_cm2": 440.0,
        "recommended_speed_sph": 8500,
        "target_ph": 5.25,
        "target_roller_temp_c": 19.5,
    },
    "POLYETHYLENE_FILM": {
        "name": "Polyethylene Plastic Film (80 µm)",
        "target_power_kw": 15.0,
        "target_intensity_mw_cm2": 320.0,
        "recommended_speed_sph": 7500,
        "target_ph": 5.10,
        "target_roller_temp_c": 18.0,
    }
}

