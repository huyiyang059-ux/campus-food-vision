"""Nutrition lookup and calculation orchestration."""

from __future__ import annotations

from campus_food_vision.contracts import NutritionEstimate
from campus_food_vision.nutrition.repository import NutritionRepository


class NutritionService:
    """Resolve a dish and serving into a nutrition estimate.

    TODO:
    - Validate that the class exists.
    - Resolve a named serving or explicit gram value.
    - Return a clear missing-data error instead of a default value.
    - Add the required non-medical disclaimer.
    """

    def __init__(self, repository: NutritionRepository) -> None:
        self.repository = repository

    def estimate(
        self,
        class_id: str,
        *,
        serving_name: str | None = None,
        serving_g: float | None = None,
    ) -> NutritionEstimate:
        """Calculate a nutrition estimate for the selected dish and serving."""

        raise NotImplementedError("Implement nutrition service orchestration.")
