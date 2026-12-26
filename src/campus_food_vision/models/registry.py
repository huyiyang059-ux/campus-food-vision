"""Central registry for supported model architectures."""

from __future__ import annotations

from typing import Any


def get_model(name: str, *, num_classes: int, pretrained: bool = True) -> Any:
    """Create a classifier from a registered architecture name.

    TODO:
    - Register MobileNetV3 and later comparison models.
    - Validate the class count and pretrained flag.
    - Raise a clear error for unsupported architectures.
    """

    raise NotImplementedError("Implement model registry.")
