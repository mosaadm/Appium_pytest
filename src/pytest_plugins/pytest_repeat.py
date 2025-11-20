"""Separate pytest plugin that provides a `--repeat` CLI option.

This plugin maps `--repeat N` to pytest-repeat's `--count` when the
`pytest-repeat` package is installed. If the package isn't available the
plugin emits a helpful warning with install instructions.
"""
from __future__ import annotations

import warnings
import pytest


def pytest_addoption(parser: pytest.Parser) -> None:
    parser.addoption(
        "--repeat",
        type=int,
        default=0,
        help="Repeat each test N times (requires pytest-repeat: pip install pytest-repeat)",
    )


def pytest_configure(config: pytest.Config) -> None:
    repeat = 0
    try:
        repeat = config.getoption("--repeat")
    except Exception:
        # defensive: if config doesn't expose getoption for some reason
        return

    if repeat and repeat > 0:
        try:
            # If pytest-repeat is installed this module will import.
            import pytest_repeat  # type: ignore

            # pytest-repeat uses `--count` stored on config.option.count
            setattr(config.option, "count", repeat)
        except Exception:
            warnings.warn(
                "--repeat requested but pytest-repeat is not installed. "
                "Install it with: pip install pytest-repeat to enable repeating tests.",
                RuntimeWarning,
            )
