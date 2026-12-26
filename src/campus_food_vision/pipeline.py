"""High-level end-to-end meal-analysis orchestrator."""

from __future__ import annotations

from pathlib import Path

from campus_food_vision.contracts import MealAnalysisResult, Prediction
from campus_food_vision.inference.predictor import ImagePredictor
from campus_food_vision.nutrition.service import NutritionService


class MealAnalysisPipeline:
    """Coordinate prediction, user confirmation, and nutrition lookup.

    TODO:
    - Run the image predictor.
    - Return predictions for user confirmation.
    - After confirmation, request a serving and call NutritionService.
    - Preserve separate recognition and nutrition error paths.
    """

    def __init__(
        self,
        predictor: ImagePredictor,
        nutrition_service: NutritionService,
    ) -> None:
        self.predictor = predictor
        self.nutrition_service = nutrition_service

    def predict(self, image_id: str, image_path: Path, *, k: int = 3) -> MealAnalysisResult:
        """Return top-k predictions for an uploaded image."""

        raise NotImplementedError("Implement prediction stage.")

    def complete(
        self,
        result: MealAnalysisResult,
        *,
        selected_class_id: str | None = None,
        serving_name: str | None = None,
        serving_g: float | None = None,
    ) -> MealAnalysisResult:
        """Attach a confirmed class and nutrition estimate to a prediction result."""

        raise NotImplementedError("Implement confirmation and nutrition stage.")
