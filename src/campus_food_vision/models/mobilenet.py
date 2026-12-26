"""MobileNetV3 baseline model definition."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from campus_food_vision.models.base import DishClassifier


class MobileNetDishClassifier(DishClassifier):
    """Transfer-learning classifier backed by MobileNetV3.

    TODO:
    - Load pretrained weights.
    - Replace the output layer for the configured class count.
    - Expose training, evaluation, checkpoint, and top-k prediction operations.
    """

    def __init__(self, *, num_classes: int, pretrained: bool = True) -> None:
        self.num_classes = num_classes
        self.pretrained = pretrained

    def predict_top_k(self, image_path: Path, *, k: int = 3) -> list:
        """Return the model's top-k dish predictions."""

        raise NotImplementedError("Implement MobileNetV3 inference.")


def build_mobilenetv3(*, num_classes: int, pretrained: bool = True) -> Any:
    """Construct the configured MobileNetV3 baseline."""

    raise NotImplementedError("Implement MobileNetV3 construction.")
