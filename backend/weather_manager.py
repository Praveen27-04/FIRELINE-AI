
"""
FIRELINE - Weather Manager
Member 2: Backend & Data

Manages and validates weather conditions for wildfire simulation.
"""

DEFAULT_WEATHER = {
    "temperature": 32.0,
    "humidity": 45.0,
    "wind_speed": 15.0,
    "wind_direction": "N"
}

WIND_DIRECTIONS = [
    "N", "NE", "E", "SE",
    "S", "SW", "W", "NW"
]


class WeatherManager:
    """Stores and manages current simulation weather."""

    def __init__(self):
        self.weather = DEFAULT_WEATHER.copy()

    def get_weather_data(self):
        return self.weather.copy()

    def update_weather(
        self,
        temperature,
        humidity,
        wind_speed,
        wind_direction
    ):
        if not isinstance(temperature, (int, float)) or isinstance(temperature, bool):
            raise ValueError("Temperature must be numeric.")

        if not isinstance(humidity, (int, float)) or isinstance(humidity, bool):
            raise ValueError("Humidity must be numeric.")

        if not isinstance(wind_speed, (int, float)) or isinstance(wind_speed, bool):
            raise ValueError("Wind speed must be numeric.")

        if not 0 <= temperature <= 60:
            raise ValueError("Temperature must be between 0 and 60 °C.")

        if not 0 <= humidity <= 100:
            raise ValueError("Humidity must be between 0 and 100%.")

        if not 0 <= wind_speed <= 200:
            raise ValueError("Wind speed must be between 0 and 200 km/h.")

        if not isinstance(wind_direction, str):
            raise ValueError("Wind direction must be a string.")

        wind_direction = wind_direction.strip().upper()

        if wind_direction not in WIND_DIRECTIONS:
            raise ValueError(
                "Wind direction must be one of: "
                + ", ".join(WIND_DIRECTIONS)
            )

        self.weather = {
            "temperature": float(temperature),
            "humidity": float(humidity),
            "wind_speed": float(wind_speed),
            "wind_direction": wind_direction
        }

        return self.get_weather_data()

    def reset_weather(self):
        self.weather = DEFAULT_WEATHER.copy()
        return self.get_weather_data()


weather_manager = WeatherManager()


def get_weather_data():
    return weather_manager.get_weather_data()


def update_weather(temperature, humidity, wind_speed, wind_direction):
    return weather_manager.update_weather(
        temperature,
        humidity,
        wind_speed,
        wind_direction
    )


def reset_weather():
    return weather_manager.reset_weather()
