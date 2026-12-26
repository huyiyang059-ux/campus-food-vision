"""Leakage-safe dataset splitting by capture session."""

from __future__ import annotations

from pathlib import Path

from campus_food_vision.contracts import ImageRecord


def assign_splits(
    records: list[ImageRecord],
    *,
    seed: int,
    ratios: dict[str, float],
    group_by: str = "capture_session",
) -> list[ImageRecord]:
    """Assign train, validation, and test partitions.

    TODO:
    - Group records by capture session or the configured grouping key.
    - Keep every group entirely inside one partition.
    - Preserve class coverage where possible.
    - Return records with the ``split`` field populated.
    """

    raise NotImplementedError("Implement leakage-safe group splitting.")


def write_split_manifest(records: list[ImageRecord], path: Path) -> None:
    """Persist the frozen split for experiment reproducibility."""

    raise NotImplementedError("Implement split-manifest output.")
