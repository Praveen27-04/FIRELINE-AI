"""
FIRELINE - Abstract Fire Spread Simulator
PS1: THE WIND SHIFT

Educational synthetic grid simulation.
Not a real-world wildfire prediction model.
"""

import random


class FireSpreadSimulator:

    DIRECTIONS = {
        "North": (0, -1),
        "South": (0, 1),
        "East": (1, 0),
        "West": (-1, 0),
        "Northeast": (1, -1),
        "Northwest": (-1, -1),
        "Southeast": (1, 1),
        "Southwest": (-1, 1)
    }

    NEIGHBOURS = [
        (-1, -1), (0, -1), (1, -1),
        (-1, 0),           (1, 0),
        (-1, 1),  (0, 1),  (1, 1)
    ]

    def __init__(self, grid_size=64, seed=42):

        self.grid_size = grid_size
        self.random = random.Random(seed)

        # 0 = Unburned, 1 = Burning, 2 = Burned
        self.grid = [
            [0 for _ in range(grid_size)]
            for _ in range(grid_size)
        ]

        self.wind_direction = "North"
        self.wind_speed = 15
        self.temperature = 32
        self.humidity = 45
        self.simulation_step = 0

    def add_ignition(self, location):

        x, y = location

        if not (
            0 <= x < self.grid_size
            and 0 <= y < self.grid_size
        ):
            raise ValueError("Ignition outside simulation grid")

        if self.grid[y][x] == 0:
            self.grid[y][x] = 1
            return True

        return False

    def update_environment(
        self,
        wind_direction=None,
        wind_speed=None,
        temperature=None,
        humidity=None
    ):

        if wind_direction is not None:
            if wind_direction not in self.DIRECTIONS:
                raise ValueError("Invalid wind direction")
            self.wind_direction = wind_direction

        if wind_speed is not None:
            self.wind_speed = max(0, wind_speed)

        if temperature is not None:
            self.temperature = temperature

        if humidity is not None:
            self.humidity = max(0, min(100, humidity))

    def _get_spread_score(self, dx, dy):

        wind_x, wind_y = self.DIRECTIONS[
            self.wind_direction
        ]

        alignment = dx * wind_x + dy * wind_y

        score = 0.18

        score += min(self.temperature, 50) * 0.002
        score += min(self.wind_speed, 60) * 0.002
        score -= self.humidity * 0.0015

        if alignment > 0:
            score += 0.10
        elif alignment < 0:
            score -= 0.04

        return max(0.03, min(score, 0.65))

    def step(self):

        new_burning = set()
        currently_burning = []

        for y in range(self.grid_size):
            for x in range(self.grid_size):
                if self.grid[y][x] == 1:
                    currently_burning.append((x, y))

        for x, y in currently_burning:

            for dx, dy in self.NEIGHBOURS:

                nx = x + dx
                ny = y + dy

                if not (
                    0 <= nx < self.grid_size
                    and 0 <= ny < self.grid_size
                ):
                    continue

                if self.grid[ny][nx] != 0:
                    continue

                probability = self._get_spread_score(dx, dy)

                if self.random.random() < probability:
                    new_burning.add((nx, ny))

        for x, y in currently_burning:
            self.grid[y][x] = 2

        for x, y in new_burning:
            self.grid[y][x] = 1

        self.simulation_step += 1

        return self.get_stats()

    def get_stats(self):

        burning = 0
        burned = 0

        for row in self.grid:
            for cell in row:
                if cell == 1:
                    burning += 1
                elif cell == 2:
                    burned += 1

        total = self.grid_size * self.grid_size

        return {
            "step": self.simulation_step,
            "burning_cells": burning,
            "burned_cells": burned,
            "unburned_cells": total - burning - burned,
            "total_affected": burning + burned,
            "fire_fronts": self.count_fire_fronts()
        }

    def count_fire_fronts(self):

        visited = set()
        fronts = 0

        for y in range(self.grid_size):
            for x in range(self.grid_size):

                if self.grid[y][x] != 1:
                    continue

                if (x, y) in visited:
                    continue

                fronts += 1
                stack = [(x, y)]
                visited.add((x, y))

                while stack:
                    cx, cy = stack.pop()

                    for dx, dy in self.NEIGHBOURS:
                        nx = cx + dx
                        ny = cy + dy

                        if not (
                            0 <= nx < self.grid_size
                            and 0 <= ny < self.grid_size
                        ):
                            continue

                        if (
                            self.grid[ny][nx] == 1
                            and (nx, ny) not in visited
                        ):
                            visited.add((nx, ny))
                            stack.append((nx, ny))

        return fronts


if __name__ == "__main__":

    simulator = FireSpreadSimulator()

    simulator.add_ignition((10, 10))
    simulator.add_ignition((45, 45))

    print("FIRELINE - FIRE SPREAD TEST")
    print("Initial:", simulator.get_stats())

    for _ in range(5):
        print("Simulation:", simulator.step())

    simulator.update_environment(
        wind_direction="South",
        wind_speed=35
    )

    print("\nWind conditions updated.")
    print("New environment:", simulator.wind_direction,
          simulator.wind_speed)

    print("After wind shift:", simulator.step())
