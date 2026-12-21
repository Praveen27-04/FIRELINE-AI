from ai_engine.fire_spread import FireSpreadSimulator
from ai_engine.risk_prediction import RiskPredictor
from backend.ps1_simulation_manager import SimulationManager
from backend.response_effect_model import ResponseEffectModel


DIRECTION_MAP = {
    "North-East": "Northeast",
    "North-West": "Northwest",
    "South-East": "Southeast",
    "South-West": "Southwest",
}


def normalize_direction(direction):
    return DIRECTION_MAP.get(direction, direction)


def run_baseline(
    total_steps=15,
    temperature=32,
    humidity=45,
    wind_speed=15,
    wind_direction="North"
):
    simulator = FireSpreadSimulator(grid_size=64, seed=42)

    simulator.update_environment(
        temperature=temperature,
        humidity=humidity,
        wind_speed=wind_speed,
        wind_direction=normalize_direction(wind_direction)
    )

    predictor = RiskPredictor(grid_size=64)

    simulator.add_ignition((10, 10))
    simulator.add_ignition((45, 45))

    for _ in range(total_steps):
        simulator.step()

    risk_grid = predictor.generate_risk_grid(
        simulator.grid,
        simulator.temperature,
        simulator.humidity,
        simulator.wind_speed
    )

    return {
        "fire": simulator.get_stats(),
        "risk": predictor.get_summary(risk_grid),
        "wind_direction": simulator.wind_direction,
        "wind_speed": simulator.wind_speed,
        "events": 0,
        "failed_units": [],
        "allocations": None,
        "deployment_metrics": None
    }


def run_adapted(
    total_steps=15,
    temperature=32,
    humidity=45,
    wind_speed=15,
    wind_direction="North"
):
    manager = SimulationManager(
        grid_size=64,
        temperature=temperature,
        humidity=humidity,
        wind_speed=wind_speed,
        wind_direction=wind_direction
    )

    manager.run_simulation(total_steps=total_steps)

    final_result = manager.results_history[-1]

    response_model = ResponseEffectModel()
    deployment_metrics = response_model.evaluate(
        manager.units,
        manager.allocations
    )

    return {
        "fire": final_result["fire"],
        "risk": final_result["risk"],
        "wind_direction": final_result["wind_direction"],
        "wind_speed": final_result["wind_speed"],
        "events": len(manager.event_history),
        "failed_units": [
            unit.unit_id
            for unit in manager.units
            if unit.status == "Failed"
        ],
        "allocations": manager.allocations,
        "deployment_metrics": deployment_metrics
    }


def compare_strategies(
    total_steps=15,
    temperature=32,
    humidity=45,
    wind_speed=15,
    wind_direction="North"
):
    settings = {
        "total_steps": total_steps,
        "temperature": temperature,
        "humidity": humidity,
        "wind_speed": wind_speed,
        "wind_direction": wind_direction
    }

    baseline = run_baseline(**settings)
    adapted = run_adapted(**settings)

    print("\nFIRELINE - BASELINE VS ADAPTED")
    print("=" * 55)
    print("Shared starting environment:")
    print(
        f"{temperature} °C | {humidity}% humidity | "
        f"{wind_direction} {wind_speed} km/h"
    )

    print("\nBASELINE")
    print("Fire:", baseline["fire"])
    print("Risk:", baseline["risk"])

    print("\nADAPTED")
    print("Fire:", adapted["fire"])
    print("Risk:", adapted["risk"])
    print("Events:", adapted["events"])
    print("Failed units:", adapted["failed_units"])
    print("Allocations:", adapted["allocations"])

    return {
        "baseline": baseline,
        "adapted": adapted
    }


if __name__ == "__main__":
    compare_strategies()
