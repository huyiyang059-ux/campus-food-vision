"""Top-k prediction service."""

from __future__ import annotations

from pathlib import Path

from campus_food_vision.contracts import Prediction
from campus_food_vision.models.base import DishClassifier


class ImagePredictor:
    """Convert one image into ranked dish predictions.

    TODO:
    - Preprocess the image.
    - Call the configured classifier.
    - Convert logits or probabilities into sorted predictions.
    - Apply confidence thresholds and low-confidence handling.
    """

    def __init__(self, classifier: DishClassifier) -> None:
        self.classifier = classifier

    def predict(self, image_path: Path, *, k: int = 3) -> list[Prediction]:
        """Return the top-k predictions for one image."""

        raise NotImplementedError("Implement image prediction.")
