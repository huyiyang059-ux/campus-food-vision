"""Dataset integrity and quality checks."""

from __future__ import annotations

from pathlib import Path

from campus_food_vision.contracts import ImageRecord, NutritionRecord, ValidationReport


def validate_dataset(
    image_records: list[ImageRecord],
    nutrition_records: list[NutritionRecord],
    *,
    dataset_root: Path,
) -> ValidationReport:
    """Validate paths, labels, duplicates, splits, and nutrition coverage.

    TODO:
    - Check file existence and readability.
    - Detect duplicate IDs and near-duplicate paths.
    - Confirm every class exists in the taxonomy and nutrition table.
    - Verify that capture sessions do not cross splits.
    - Produce class counts and split statistics.
    """

    raise NotImplementedError("Implement dataset validation.")
