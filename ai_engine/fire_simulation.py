
import numpy as np

from ai_engine.fire_simulation import run_simulation


def test_fire_simulation():

    forest_data = {
        "elevation": np.ones((64, 64)),
        "slope": np.ones((64, 64)) * 0.5,
        "vegetation": np.ones((64, 64)) * 0.8,
        "moisture": np.ones((64, 64)) * 0.2
    }

    result = run_simulation(
        forest_data,
        ignition_point=(32, 32),
        steps=5,
        seed=42
    )

    assert result["fire_grid"].shape == (64, 64)

    assert result["risk_map"].shape == (64, 64)

    assert len(result["history"]) == 6

    assert result["fire_grid"][32, 32] == 2

    assert result["burned_cells"] >= 0

    print("FIRELINE simulation test passed!")


if __name__ == "__main__":
    test_fire_simulation()
