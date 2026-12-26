"""Storage abstraction for standard-serving nutrition records."""

from __future__ import annotations

from pathlib import Path
from typing import Protocol

from campus_food_vision.contracts import NutritionRecord


class NutritionRepository(Protocol):
    """Read interface used by the nutrition service."""

    def get(self, class_id: str, serving_name: str) -> NutritionRecord | None:
        """Return a matching serving record or ``None``."""

        ...


class CsvNutritionRepository:
    """Load nutrition entries from the tracked CSV manifest."""

    def __init__(self, manifest_path: Path) -> None:
        self.manifest_path = manifest_path

    def get(self, class_id: str, serving_name: str) -> NutritionRecord | None:
        """Look up one class and serving size."""

        raise NotImplementedError("Implement CSV nutrition lookup.")

    def list_servings(self, class_id: str) -> list[str]:
        """Return available serving names for a dish class."""

        raise NotImplementedError("Implement serving enumeration.")
