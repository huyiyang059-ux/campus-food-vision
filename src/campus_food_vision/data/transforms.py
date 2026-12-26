"""Image preprocessing and augmentation definitions."""

from __future__ import annotations

from typing import Any


def build_train_transforms(image_size: int) -> Any:
    """Create the training augmentation pipeline.

    TODO:
    - Resize and crop to the configured input size.
    - Apply only augmentation choices validated by the experiment plan.
    - Normalise with the pretrained-model image statistics.
    """

    raise NotImplementedError("Implement training transforms.")


def build_eval_transforms(image_size: int) -> Any:
    """Create the deterministic validation and test preprocessing pipeline."""

    raise NotImplementedError("Implement evaluation transforms.")
