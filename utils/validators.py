
"""Input validation utilities for FIRELINE."""


def validate_grid_size(size):
    if not isinstance(size, int) or size <= 0:
        raise ValueError("Grid size must be a positive integer.")

    return True


def validate_environment(temperature, humidity, wind_speed):
    if not 10 <= temperature <= 50:
        raise ValueError("Temperature must be between 10 and 50.")

    if not 0 <= humidity <= 100:
        raise ValueError("Humidity must be between 0 and 100.")

    if not 0 <= wind_speed <= 60:
        raise ValueError("Wind speed must be between 0 and 60.")

    return True


def validate_risk_value(risk):
    if not isinstance(risk, (int, float)):
        raise ValueError("Risk must be numeric.")

    if not 0 <= risk <= 100:
        raise ValueError("Risk must be between 0 and 100.")

    return True
