"""Read and write tracked dataset manifests."""

from __future__ import annotations

from pathlib import Path

from campus_food_vision.contracts import ImageRecord, NutritionRecord


def load_image_manifest(path: Path) -> list[ImageRecord]:
    """Load ``images.csv`` into typed image records.

    TODO:
    - Validate required columns.
    - Convert paths and split values.
    - Report duplicate image IDs and malformed rows.
    """

    raise NotImplementedError("Implement image-manifest loading.")


def load_nutrition_manifest(path: Path) -> list[NutritionRecord]:
    """Load ``nutrition.csv`` into typed nutrition records.

    TODO:
    - Validate required columns and numeric ranges.
    - Preserve database source and substitution notes.
    """

    raise NotImplementedError("Implement nutrition-manifest loading.")


def save_image_manifest(records: list[ImageRecord], path: Path) -> None:
    """Write image records to a stable, versioned CSV manifest."""

    raise NotImplementedError("Implement image-manifest serialisation.")
