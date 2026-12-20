"""
FIRELINE - Synthetic Risk Prediction Engine
PS1: THE WIND SHIFT

Rule-based educational risk scoring.
Not a trained ML model or real-world forecast.
"""


class RiskPredictor:

    def __init__(self, grid_size=64):
        self.grid_size = grid_size

    def calculate_environmental_risk(
        self,
        temperature,
        humidity,
        wind_speed
    ):
        temperature = max(0, min(50, temperature))
        humidity = max(0, min(100, humidity))
        wind_speed = max(0, min(60, wind_speed))

        score = (
            temperature * 0.8
            + (100 - humidity) * 0.25
            + wind_speed * 0.5
        )

        return max(0, min(100, round(score, 2)))

    def get_category(self, score):

        if score >= 80:
            return "Critical"
        elif score >= 60:
            return "High"
        elif score >= 40:
            return "Moderate"
        return "Low"

    def calculate_cell_risk(
        self,
        fire_grid,
        x,
        y,
        environmental_risk
    ):

        burning_neighbours = 0
        grid_size = len(fire_grid)

        for dy in range(-1, 2):
            for dx in range(-1, 2):

                if dx == 0 and dy == 0:
                    continue

                nx = x + dx
                ny = y + dy

                if (
                    0 <= nx < grid_size
                    and 0 <= ny < grid_size
                    and fire_grid[ny][nx] == 1
                ):
                    burning_neighbours += 1

        fire_influence = min(
            40,
            burning_neighbours * 10
        )

        current_state = fire_grid[y][x]

        if current_state == 1:
            fire_influence = 100
        elif current_state == 2:
            fire_influence = max(fire_influence, 50)

        score = (
            environmental_risk * 0.6
            + fire_influence * 0.4
        )

        score = round(max(0, min(100, score)), 2)

        return {
            "score": score,
            "category": self.get_category(score)
        }

    def generate_risk_grid(
        self,
        fire_grid,
        temperature,
        humidity,
        wind_speed
    ):

        environmental_risk = self.calculate_environmental_risk(
            temperature,
            humidity,
            wind_speed
        )

        risk_grid = []

        for y in range(self.grid_size):
            row = []

            for x in range(self.grid_size):

                result = self.calculate_cell_risk(
                    fire_grid,
                    x,
                    y,
                    environmental_risk
                )

                row.append(result["score"])

            risk_grid.append(row)

        return risk_grid

    def get_summary(self, risk_grid):

        counts = {
            "Low": 0,
            "Moderate": 0,
            "High": 0,
            "Critical": 0
        }

        scores = []

        for row in risk_grid:
            for score in row:
                scores.append(score)
                counts[self.get_category(score)] += 1

        total = len(scores)

        return {
            "average_risk": round(sum(scores) / total, 2),
            "maximum_risk": max(scores),
            "minimum_risk": min(scores),
            "risk_categories": counts,
            "high_critical_cells": (
                counts["High"] + counts["Critical"]
            )
        }


if __name__ == "__main__":

    from ai_engine.fire_spread import FireSpreadSimulator

    simulator = FireSpreadSimulator()

    simulator.add_ignition((10, 10))
    simulator.add_ignition((45, 45))

    for _ in range(5):
        simulator.step()

    simulator.update_environment(
        wind_direction="South",
        wind_speed=35
    )

    predictor = RiskPredictor()

    risk_grid = predictor.generate_risk_grid(
        simulator.grid,
        temperature=32,
        humidity=45,
        wind_speed=35
    )

    print("\nFIRELINE - RISK PREDICTION TEST")
    print("=" * 40)
    print(predictor.get_summary(risk_grid))
