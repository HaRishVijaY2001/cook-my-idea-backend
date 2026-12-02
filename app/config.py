"""Load backend settings and private API credentials from environment variables."""

import os
from dataclasses import dataclass
from pathlib import Path


def _load_env_file() -> None:
    """Load .env values without overriding variables already in the environment."""
    env_file = Path(".env")
    if not env_file.is_file():
        return

    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip("\"'")
        if key and key not in os.environ:
            os.environ[key] = value


@dataclass
class Settings:
    """Application settings populated from environment variables and .env."""

    groq_api_key: str
    groq_model: str
    frontend_origin: str = "http://localhost:5173"


_load_env_file()

# Create one settings object for use by the rest of the backend.
settings = Settings(
    groq_api_key=os.environ["GROQ_API_KEY"],
    groq_model=os.environ["GROQ_MODEL"],
    frontend_origin=os.getenv("FRONTEND_ORIGIN", "http://localhost:5173"),
)