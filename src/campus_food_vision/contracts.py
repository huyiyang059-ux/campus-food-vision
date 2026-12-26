"""Shared data contracts used across data, model, nutrition, and UI layers.

These dataclasses define the boundary between modules. Concrete algorithms
should exchange these objects instead of passing loosely structured
dictionaries between layers.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Any


class Split(str, Enum):
    """Dataset partitions used for model selection and final evaluation."""

    TRAIN = "train"
    VAL = "val"
    TEST = "test"


@dataclass(frozen=True, slots=True)
class ImageRecord:
    """One image-manifest row.

    ``capture_session`` identifies the original tray or capture session. It is
    required so splitting can group related photographs and prevent leakage.
    """

    image_id: str
    path: Path
    class_id: str
    location: str
    capture_session: str
    collector: str
    split: Split | None = None


@dataclass(frozen=True, slots=True)
class NutritionRecord:
    """One standard-serving nutrition record for a dish class."""

    class_id: str
    serving_name: str
    serving_g: float
    energy_kcal: float
    protein_g: float
    fat_g: float
    carbohydrate_g: float
    source: str
    note: str = ""


@dataclass(frozen=True, slots=True)
class Prediction:
    """One class prediction produced by a classifier."""

    class_id: str
    class_name: str
    confidence: float


@dataclass(frozen=True, slots=True)
class NutrientValues:
    """Nutrient values for a meal estimate."""

    energy_kcal: float
    protein_g: float
    fat_g: float
    carbohydrate_g: float


@dataclass(frozen=True, slots=True)
class NutritionEstimate:
    """Nutrition estimate returned for a selected dish and serving."""

    class_id: str
    serving_name: str
    serving_g: float
    values: NutrientValues
    source: str
    estimate_note: str


@dataclass(frozen=True, slots=True)
class MealAnalysisResult:
    """Complete application result for one image and selected serving."""

    image_id: str
    predictions: list[Prediction]
    selected_class_id: str | None = None
    nutrition: NutritionEstimate | None = None


@dataclass(frozen=True, slots=True)
class ValidationIssue:
    """One dataset validation finding."""

    severity: str
    code: str
    message: str
    record_id: str | None = None


@dataclass(frozen=True, slots=True)
class ValidationReport:
    """Validation summary for images, labels, splits, and nutrition data."""

    issues: list[ValidationIssue] = field(default_factory=list)
    statistics: dict[str, Any] = field(default_factory=dict)

    @property
    def is_valid(self) -> bool:
        """Return whether no blocking error was recorded."""

        raise NotImplementedError("Implement validation severity policy.")


@dataclass(frozen=True, slots=True)
class ExperimentRecord:
    """Metadata and metrics captured for one reproducible experiment run."""

    experiment_id: str
    date: str
    config_path: Path
    dataset_version: str
    model_name: str
    random_seed: int
    metrics: dict[str, float] = field(default_factory=dict)
    notes: str = ""
