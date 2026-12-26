"""Command-line interface for team workflows."""

from __future__ import annotations

import argparse
from typing import Sequence


def build_parser() -> argparse.ArgumentParser:
    """Create the future CLI command tree.

    TODO:
    - Add ``validate-data`` and ``split-data`` commands.
    - Add ``train`` and ``evaluate`` commands.
    - Add ``predict`` with top-k and serving options.
    - Add a ``doctor`` command for environment/data checks.
    """

    raise NotImplementedError("Implement CLI parser.")


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line application and return an exit code."""

    raise NotImplementedError("Implement CLI dispatch.")
