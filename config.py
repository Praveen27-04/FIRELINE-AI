
"""
FIRELINE - Central Project Configuration
"""

from pathlib import Path

# --------------------------------------------------
# PROJECT INFORMATION
# --------------------------------------------------

PROJECT_NAME = "FIRELINE"
PROJECT_VERSION = "1.0.0"

PROJECT_DESCRIPTION = (
    "Autonomous Wildfire Simulation "
    "and Containment Intelligence System"
)

PROJECT_MODE = "SIMULATION"

# --------------------------------------------------
# PROJECT DIRECTORIES
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

FRONTEND_DIR = BASE_DIR / "frontend"
BACKEND_DIR = BASE_DIR / "backend"
AI_ENGINE_DIR = BASE_DIR / "ai_engine"
AGENTS_DIR = BASE_DIR / "agents"
DATA_DIR = BASE_DIR / "data"
UTILS_DIR = BASE_DIR / "utils"
TESTS_DIR = BASE_DIR / "tests"
DOCS_DIR = BASE_DIR / "docs"

RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
SYNTHETIC_DATA_DIR = DATA_DIR / "synthetic"

# --------------------------------------------------
# DATABASE
# --------------------------------------------------

DEFAULT_DATABASE_PATH = DATA_DIR / "fireguard.db"

# --------------------------------------------------
# FOREST GRID CONFIGURATION
# --------------------------------------------------

GRID_SIZE = 64
TOTAL_CELLS = GRID_SIZE * GRID_SIZE

# Simulated grid settings, not real geographic measurements.
CELL_SIZE_METERS = 100

# --------------------------------------------------
# SIMULATION CONFIGURATION
# --------------------------------------------------

SIMULATION_INTERVAL_MINUTES = 10

DEFAULT_SIMULATION_SPEED = 1.0

DEFAULT_SIMULATION_STEPS = 100

# --------------------------------------------------
# ENVIRONMENTAL DEFAULTS
# --------------------------------------------------

DEFAULT_TEMPERATURE = 32.0
DEFAULT_HUMIDITY = 45.0
DEFAULT_WIND_SPEED = 15.0
DEFAULT_WIND_DIRECTION = "North"

TEMPERATURE_RANGE = (10, 50)
HUMIDITY_RANGE = (0, 100)
WIND_SPEED_RANGE = (0, 60)

WIND_DIRECTIONS = [
    "North",
    "South",
    "East",
    "West",
    "North-East",
    "North-West",
    "South-East",
    "South-West",
]

# --------------------------------------------------
# RISK CLASSIFICATION
# --------------------------------------------------

RISK_LOW_MAX = 39
RISK_MODERATE_MAX = 59
RISK_HIGH_MAX = 79
RISK_CRITICAL_MIN = 80

# --------------------------------------------------
# APPLICATION SETTINGS
# --------------------------------------------------

STREAMLIT_PORT = 8502
API_HOST = "127.0.0.1"
API_PORT = 8000

DEBUG_MODE = True
