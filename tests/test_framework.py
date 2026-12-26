"""Structural checks for the initial project scaffold."""

from __future__ import annotations

import importlib

from campus_food_vision.contracts import ImageRecord, Prediction, Split


MODULES = [
    "campus_food_vision.cli",
    "campus_food_vision.config",
    "campus_food_vision.contracts",
    "campus_food_vision.pipeline",
    "campus_food_vision.data.dataset",
    "campus_food_vision.data.manifest",
    "campus_food_vision.data.splitter",
    "campus_food_vision.data.transforms",
    "campus_food_vision.data.validator",
    "campus_food_vision.inference.predictor",
    "campus_food_vision.inference.preprocessor",
    "campus_food_vision.models.base",
    "campus_food_vision.models.mobilenet",
    "campus_food_vision.models.registry",
    "campus_food_vision.nutrition.converter",
    "campus_food_vision.nutrition.repository",
    "campus_food_vision.nutrition.service",
    "campus_food_vision.training.experiment",
    "campus_food_vision.training.metrics",
    "campus_food_vision.training.trainer",
]


def test_framework_modules_import() -> None:
    """Every scaffold module should import without optional dependencies."""

    for module_name in MODULES:
        assert importlib.import_module(module_name)


def test_core_contracts_are_constructible() -> None:
    """The shared prediction contracts should be usable from day one."""

    prediction = Prediction(
        class_id="F01",
        class_name="Nasi Lemak",
        confidence=0.9,
    )
    assert prediction.class_id == "F01"
    assert Split.TRAIN.value == "train"
    assert ImageRecord.__dataclass_fields__["capture_session"]
