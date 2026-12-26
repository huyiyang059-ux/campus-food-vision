"""Configuration schemas and loading boundary.

The YAML files in ``configs/`` are the source of runtime settings. Parsing and
validation are intentionally deferred until the first implementation sprint.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class DatasetConfig:
    """Dataset paths and image settings."""

    images_manifest: Path
    classes_file: Path
    image_size: int


@dataclass(frozen=True, slots=True)
class ModelConfig:
    """Model architecture settings."""

    architecture: str
    pretrained: bool


@dataclass(frozen=True, slots=True)
class TrainingConfig:
    """Optimisation and training settings."""

    batch_size: int
    epochs: int
    learning_rate: float


@dataclass(frozen=True, slots=True)
class OutputConfig:
    """Locations for generated model and log artifacts."""

    checkpoint_dir: Path
    log_dir: Path


@dataclass(frozen=True, slots=True)
class ProjectConfig:
    """Validated project configuration for one run."""

    experiment_id: str
    seed: int
    dataset: DatasetConfig
    model: ModelConfig
    training: TrainingConfig
    outputs: OutputConfig


def load_config(path: Path) -> ProjectConfig:
    """Load and validate a YAML project configuration.

    TODO:
    - Parse YAML.
    - Validate required keys and types.
    - Resolve paths relative to the repository root.
    - Reject unknown architectures and invalid numeric ranges.
    """

    raise NotImplementedError("Implement configuration loading.")
