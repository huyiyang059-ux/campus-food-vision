"""Model-facing dataset abstraction."""

from __future__ import annotations

from pathlib import Path
from typing import Any

from campus_food_vision.contracts import ImageRecord, Split


class MealImageDataset:
    """PyTorch-compatible meal-image dataset.

    TODO:
    - Filter records by split.
    - Apply image transforms.
    - Return image tensors and integer class labels.
    - Map class IDs consistently through the configured taxonomy.
    """

    def __init__(
        self,
        records: list[ImageRecord],
        *,
        dataset_root: Path,
        split: Split,
    ) -> None:
        self.records = records
        self.dataset_root = dataset_root
        self.split = split

    def __len__(self) -> int:
        """Return the number of records in the selected split."""

        raise NotImplementedError("Implement split filtering.")

    def __getitem__(self, index: int) -> Any:
        """Return the image tensor and class label for one sample."""

        raise NotImplementedError("Implement image loading and preprocessing.")
