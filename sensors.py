
import random
from datetime import datetime, timezone


def generate_sensor_readings():
    """Generate synthetic forest environmental readings."""

    temperature = round(random.uniform(22, 48), 2)
    smoke = round(random.uniform(0, 100), 2)
    humidity = round(random.uniform(15, 90), 2)
    wind_speed = round(random.uniform(0, 45), 2)

    wind_directions = [
        "North", "South", "East", "West",
        "North-East", "North-West",
        "South-East", "South-West"
    ]

    wind_direction = random.choice(wind_directions)

    if smoke >= 70 or temperature >= 42:
        risk = "High"
    elif smoke >= 40 or temperature >= 35:
        risk = "Moderate"
    else:
        risk = "Low"

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "data_type": "synthetic_simulation",
        "sensors": {
            "temperature": {
                "value": temperature,
                "unit": "°C"
            },
            "smoke": {
                "value": smoke,
                "unit": "%"
            },
            "humidity": {
                "value": humidity,
                "unit": "%"
            },
            "wind": {
                "speed": wind_speed,
                "speed_unit": "km/h",
                "direction": wind_direction
            }
        },
        "risk_level": risk
    }
