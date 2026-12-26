"""Scale reference nutrition values to a selected serving size."""

from __future__ import annotations

from campus_food_vision.contracts import (
    NutrientValues,
    NutritionEstimate,
    NutritionRecord,
)


def convert_serving(record: NutritionRecord, selected_serving_g: float) -> NutritionEstimate:
    """Scale a reference record to the selected serving mass.

    Formula:

    ``selected = reference * selected_serving_g / record.serving_g``

    TODO:
    - Validate positive serving values.
    - Preserve source and uncertainty notes.
    - Optionally produce a documented estimate range.
    """

    raise NotImplementedError("Implement serving conversion.")


def scale_nutrients(record: NutritionRecord, factor: float) -> NutrientValues:
    """Scale all supported nutrient fields by one positive factor."""

    raise NotImplementedError("Implement nutrient scaling.")
