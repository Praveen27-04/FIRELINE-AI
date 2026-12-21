"""Regression tests for FIRELINE's synthetic PS1 implementation."""

import unittest

import numpy as np

from ai_engine.fire_simulation import run_simulation
from backend.ps1_simulation_manager import SimulationManager


class FirelineMissionTests(unittest.TestCase):
    def test_ps1_mission_executes_all_three_events(self):
        manager = SimulationManager()
        results = manager.run_simulation(total_steps=15)

        self.assertEqual(len(results), 15)
        self.assertEqual(
            [event["event_type"] for event in manager.event_history],
            ["WIND_SHIFT", "UNIT_FAILURE", "SECONDARY_IGNITION"],
        )
        self.assertEqual(manager.event_history[0]["step"], 5)
        self.assertEqual(manager.event_history[1]["step"], 8)
        self.assertEqual(manager.event_history[2]["step"], 11)
        self.assertEqual(manager.event_history[2]["location"], (48, 45))
        self.assertEqual(manager.simulator.wind_direction, "South")
        self.assertEqual(manager.simulator.wind_speed, 35)
        self.assertIn("F002", [unit.unit_id for unit in manager.units if unit.status == "Failed"])
        self.assertEqual(results[-1]["fire"]["total_affected"], 260)

    def test_fire_simulation_compatibility_api(self):
        forest_data = {
            "elevation": np.ones((64, 64)),
            "slope": np.ones((64, 64)) * 0.5,
            "vegetation": np.ones((64, 64)) * 0.8,
            "moisture": np.ones((64, 64)) * 0.2,
        }
        result = run_simulation(
            forest_data, ignition_point=(32, 32), steps=5, seed=42
        )

        self.assertEqual(result["fire_grid"].shape, (64, 64))
        self.assertEqual(result["risk_map"].shape, (64, 64))
        self.assertEqual(len(result["history"]), 6)
        self.assertEqual(int(result["fire_grid"][32, 32]), 2)
        self.assertEqual(result["steps"], 5)

    def test_controlled_response_does_not_change_fire_spread(self):
        response_enabled = SimulationManager()
        response_disabled = SimulationManager()
        response_disabled.reallocate_resources = lambda: []

        enabled_results = response_enabled.run_simulation(total_steps=15)
        disabled_results = response_disabled.run_simulation(total_steps=15)

        enabled_fire = [item["fire"] for item in enabled_results]
        disabled_fire = [item["fire"] for item in disabled_results]
        self.assertEqual(enabled_fire, disabled_fire)
        self.assertTrue(response_enabled.allocations["allocations"])
        self.assertEqual(response_disabled.allocations, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
