"""Model-layer protocols shared by training and inference."""

from __future__ import annotations

from pathlib import Path
from typing import Protocol

from campus_food_vision.contracts import Prediction


class DishClassifier(Protocol):
    """Interface implemented by a trained dish classifier."""

    def predict_top_k(self, image_path: Path, *, k: int = 3) -> list[Prediction]:
        """Return up to ``k`` predictions ordered from highest confidence."""

        ...
