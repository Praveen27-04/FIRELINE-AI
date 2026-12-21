
"""
FIRELINE - Simulation Manager
Member 2: Backend & Data

Central integration module for backend components.

Integrated:
1. Forest Data Generator
2. Weather Manager
3. Results Manager
4. Firefighting Units
5. Resource Optimisation
6. Unit Movement

AI fire-risk prediction and simulation will be
connected after Member 3's interfaces are confirmed.
"""

from copy import deepcopy

from backend.data_generator import generate_forest

from backend.weather_manager import (
    get_weather_data as read_weather,
    update_weather as change_weather,
    reset_weather as restore_weather
)

from backend.results_manager import (
    get_analytics as calculate_analytics
)

from agents.firefighting_units import units as DEFAULT_UNITS

from agents.resource_optimisation import allocate_resources

from agents.unit_movement import (
    calculate_distance,
    find_nearest_unit
)


# --------------------------------------------------
# INITIALISE SHARED SIMULATION STATE
# --------------------------------------------------

def create_firefighting_units():
    """Create fresh copies of default firefighting units."""
    return deepcopy(DEFAULT_UNITS)


_forest_data = generate_forest()
_simulation_step = 0
_simulation_time = 0.0
_simulation_status = "ready"

_fire_spread_history = []
_firefighting_units = create_firefighting_units()
_optimization_results = {}


# --------------------------------------------------
# FOREST DATA
# --------------------------------------------------

def get_forest_data():
    """Return current forest dataset."""
    return _forest_data


# --------------------------------------------------
# WEATHER MANAGEMENT
# --------------------------------------------------

def get_weather_data():
    """Return current weather conditions."""
    return read_weather()


def update_weather(temperature, humidity, wind_speed, wind_direction):
    """Validate and update weather conditions."""
    return change_weather(
        temperature,
        humidity,
        wind_speed,
        wind_direction
    )


# --------------------------------------------------
# AI AND FIRE SIMULATION INTEGRATION
# --------------------------------------------------

def calculate_fire_risk():
    """Connect to Member 3's risk prediction module."""
    raise NotImplementedError(
        "Fire risk prediction is not connected yet. "
        "Waiting for Member 3's module interface."
    )


def start_simulation():
    """Start the fire simulation when its engine is connected."""
    raise NotImplementedError(
        "Fire simulation engine is not connected yet."
    )


def pause_simulation():
    """Pause the running simulation."""
    global _simulation_status

    if _simulation_status != "running":
        raise RuntimeError("Simulation is not running.")

    _simulation_status = "paused"

    return get_simulation_state()


def resume_simulation():
    """Resume a paused simulation."""
    global _simulation_status

    if _simulation_status != "paused":
        raise RuntimeError("Simulation is not paused.")

    raise NotImplementedError(
        "Resume integration requires Member 3's simulation engine."
    )


# --------------------------------------------------
# RESET SIMULATION
# --------------------------------------------------

def reset_simulation():
    """Reset forest, weather and simulation state."""

    global _forest_data
    global _simulation_step
    global _simulation_time
    global _simulation_status
    global _fire_spread_history
    global _firefighting_units
    global _optimization_results

    _forest_data = generate_forest()

    restore_weather()

    _simulation_step = 0
    _simulation_time = 0.0
    _simulation_status = "ready"

    _fire_spread_history = []

    _firefighting_units = create_firefighting_units()

    _optimization_results = {}

    return get_simulation_state()


# --------------------------------------------------
# SIMULATION STATE
# --------------------------------------------------

def get_simulation_state():
    """Return current simulation state."""

    return {
        "status": _simulation_status,
        "simulation_step": _simulation_step,
        "simulation_time_minutes": _simulation_time,
        "forest_data": _forest_data,
        "weather": get_weather_data()
    }


# --------------------------------------------------
# ANALYTICS
# --------------------------------------------------

def get_analytics():
    """Calculate analytics from actual current data."""

    unit_data = [
        {
            "unit_id": unit.unit_id,
            "location": unit.location,
            "water_capacity": unit.water_capacity,
            "status": unit.status.lower()
        }
        for unit in _firefighting_units
    ]

    return calculate_analytics(
        forest_data=_forest_data,
        simulation_step=_simulation_step,
        simulation_time=_simulation_time,
        firefighting_units=unit_data,
        fire_spread_history=_fire_spread_history
    )


# --------------------------------------------------
# FIREFIGHTING UNIT MANAGEMENT
# --------------------------------------------------

def get_firefighting_units():
    """Return current firefighting unit information."""

    return [
        unit.get_details()
        for unit in _firefighting_units
    ]


# --------------------------------------------------
# RESOURCE OPTIMISATION
# --------------------------------------------------

def allocate_firefighting_resources(fire_zones):
    """Allocate units according to fire-zone priority."""

    global _optimization_results

    if not isinstance(fire_zones, list):
        raise TypeError("fire_zones must be a list.")

    for zone in fire_zones:

        if not isinstance(zone, dict):
            raise TypeError(
                "Each fire zone must be a dictionary."
            )

        if not all(key in zone for key in ("name", "risk")):
            raise ValueError(
                "Each fire zone must contain name and risk."
            )

        if zone["risk"] not in ("High", "Medium", "Low"):
            raise ValueError(
                "Fire zone risk must be High, Medium or Low."
            )

    allocation_result = allocate_resources(
        _firefighting_units,
        fire_zones
    )

    # Member 3's allocator returns a structured result dictionary.
    # Keep this module's original public response shape for compatibility.
    allocations = (
        allocation_result.get("allocations", [])
        if isinstance(allocation_result, dict)
        else allocation_result
    )

    _optimization_results = {
        "allocations": allocations,
        "total_allocated_units": len(allocations),
        "total_fire_zones": len(fire_zones),
        "unassigned_zones": (
            allocation_result.get("unassigned_zones", [])
            if isinstance(allocation_result, dict)
            else []
        ),
        "failed_units": (
            allocation_result.get("failed_units", [])
            if isinstance(allocation_result, dict)
            else []
        )
    }

    return deepcopy(_optimization_results)


def get_optimization_results():
    """Return resource optimisation results."""
    return deepcopy(_optimization_results)


# --------------------------------------------------
# UNIT MOVEMENT INTEGRATION
# --------------------------------------------------

def calculate_unit_distance(unit_location, fire_location):
    """Calculate distance between a unit and fire location."""

    return calculate_distance(
        unit_location,
        fire_location
    )


def find_nearest_firefighting_unit(fire_location):
    """Find the nearest available firefighting unit."""

    return find_nearest_unit(
        _firefighting_units,
        fire_location
    )
