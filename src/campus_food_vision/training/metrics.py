"""Classification and nutrition-quality metrics."""

from __future__ import annotations

from typing import Sequence

from campus_food_vision.contracts import NutritionEstimate, Prediction


def classification_metrics(
    y_true: Sequence[str],
    predictions: Sequence[Sequence[Prediction]],
) -> dict[str, float]:
    """Compute accuracy, macro-F1, top-k accuracy, and related results.

    TODO:
    - Define label ordering.
    - Compute per-class precision, recall, and F1.
    - Return top-one, top-three, confusion-matrix, and summary values.
    """

    raise NotImplementedError("Implement classification metrics.")


def nutrition_metrics(
    reference_energy: Sequence[float],
    estimated: Sequence[NutritionEstimate],
) -> dict[str, float]:
    """Compute MAE, MAPE, and tolerance-band coverage for energy estimates.

    TODO:
    - Separate conditional error from end-to-end error.
    - Handle zero reference values explicitly.
    """

    raise NotImplementedError("Implement nutrition metrics.")
