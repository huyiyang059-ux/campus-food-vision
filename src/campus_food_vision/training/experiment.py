"""Experiment metadata and artifact persistence."""

from __future__ import annotations

from pathlib import Path

from campus_food_vision.contracts import ExperimentRecord


def save_experiment(record: ExperimentRecord, output_dir: Path) -> Path:
    """Write one experiment record and return its persisted path."""

    raise NotImplementedError("Implement experiment persistence.")


def load_experiment(path: Path) -> ExperimentRecord:
    """Load a previously saved experiment record."""

    raise NotImplementedError("Implement experiment loading.")
