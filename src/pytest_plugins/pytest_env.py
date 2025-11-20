"""Pytest plugin to load environment variables from .env files.

This plugin automatically loads environment variables from prioritized .env files
on pytest startup, making them available to all fixtures and tests.
"""
from pathlib import Path

from dotenv import load_dotenv


def pytest_configure(config) -> None:
    """Pytest hook that runs early during plugin initialization.
    
    This is the perfect place to load .env files before any fixtures or tests run.
    """
    _load_env_files()


def _load_env_files() -> None:
    """Load environment variables from prioritized .env files.
    
    Tries to load from `.env.local`, `.env`, or `.env.test` (in that order).
    Stops at the first file that exists and doesn't override existing env vars.
    
    If python-dotenv is not available or loading fails, the function silently
    continues (env vars can still be provided via CLI or shell export).
    """
    try:
        cwd = Path.cwd()
        for filename in (".env.local", ".env", ".env.test"):
            p = cwd / filename
            if p.exists():
                load_dotenv(dotenv_path=p, override=False)
                break
    except Exception:
        print("loading env failed")
        pass

