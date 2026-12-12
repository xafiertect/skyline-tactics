import unittest
from pathlib import Path

from pipelines.map_coords import MapCalibrationRegistry

CALIBRATION_FILE = Path(__file__).resolve().parents[2] / "data" / "calibration" / "maps.json"


class TestMapCalibrationRegistry(unittest.TestCase):
    def setUp(self) -> None:
        self.registry = MapCalibrationRegistry(CALIBRATION_FILE)

    def test_normalize_clamps_within_unit_square(self) -> None:
        u, v = self.registry.normalize("ascent", game_x=2500.0, game_y=-1200.0)
        self.assertGreaterEqual(u, 0.0)
        self.assertLessEqual(u, 1.0)
        self.assertGreaterEqual(v, 0.0)
        self.assertLessEqual(v, 1.0)

    def test_resolve_callout_matches_a_main(self) -> None:
        zone = self.registry.resolve_callout("ascent", 0.72, 0.62)
        self.assertEqual(zone, "A-Main")

    def test_unsupported_map_raises_key_error(self) -> None:
        with self.assertRaises(KeyError):
            self.registry.normalize("unknown_map", 0.0, 0.0)


if __name__ == "__main__":
    unittest.main()
