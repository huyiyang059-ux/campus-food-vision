"""Training orchestration for one experiment configuration."""

from __future__ import annotations

from pathlib import Path

from campus_food_vision.config import ProjectConfig
from campus_food_vision.contracts import ExperimentRecord


class Trainer:
    """Run a reproducible training and validation workflow.

    TODO:
    - Build datasets, transforms, model, optimiser, and scheduler.
    - Train for the configured schedule with early stopping.
    - Select checkpoints using validation metrics only.
    - Save a concise experiment record.
    """

    def __init__(self, config: ProjectConfig) -> None:
        self.config = config

    def run(self) -> ExperimentRecord:
        """Execute one complete training experiment."""

        raise NotImplementedError("Implement training orchestration.")

    def evaluate(self, checkpoint_path: Path) -> dict[str, float]:
        """Evaluate a checkpoint without modifying model-selection decisions."""

        raise NotImplementedError("Implement checkpoint evaluation.")
