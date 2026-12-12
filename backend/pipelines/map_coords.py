from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any


def clamp(value: float, low: float = 0.0, high: float = 1.0) -> float:
    return max(low, min(high, value))


class MapCalibrationRegistry:
    """Converts GRID in-game world coordinates (X, Y) into normalized [0.0, 1.0] minimap UV."""

    def __init__(self, calibration_file: Path) -> None:
        with calibration_file.open("r", encoding="utf-8") as fh:
            self._maps: dict[str, Any] = json.load(fh)

    def normalize(self, map_name: str, game_x: float, game_y: float) -> tuple[float, float]:
        key = map_name.lower()
        if key not in self._maps:
            raise KeyError(f"Unsupported map calibration: {map_name}")

        cfg = self._maps[key]
        u = clamp((game_y * cfg["x_multiplier"]) + cfg["x_scalar_to_add"])
        v = clamp((game_x * cfg["y_multiplier"]) + cfg["y_scalar_to_add"])
        return round(u, 4), round(v, 4)

    def resolve_callout(self, map_name: str, norm_x: float, norm_y: float) -> str:
        key = map_name.lower()
        cfg = self._maps.get(key)
        if not cfg:
            return "Unknown"

        best_name = "Unmapped"
        best_dist = float("inf")
        for zone in cfg.get("callouts", []):
            dist = math.hypot(norm_x - zone["x"], norm_y - zone["y"])
            if dist <= zone["radius"] and dist < best_dist:
                best_dist = dist
                best_name = zone["name"]
        return best_name
