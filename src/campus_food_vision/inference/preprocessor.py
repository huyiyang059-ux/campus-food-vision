"""Runtime image validation and preprocessing."""

from __future__ import annotations

from pathlib import Path
from typing import Any


def preprocess_image(image_path: Path, *, image_size: int) -> Any:
    """Validate and transform a user image for model inference.

    TODO:
    - Reject missing, unreadable, or unsupported files.
    - Match evaluation transforms exactly.
    - Optionally handle EXIF orientation.
    """

    raise NotImplementedError("Implement inference preprocessing.")
