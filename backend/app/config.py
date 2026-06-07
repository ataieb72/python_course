import json
import sys
from pathlib import Path
from typing import Any

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = "Python Crash Course"
    api_prefix: str = "/api/v1"
    # Union with str so pydantic-settings accepts comma-separated env values (not only JSON).
    cors_origins: list[str] | str = "http://localhost:5173,http://127.0.0.1:5173"
    content_dir: Path = PROJECT_ROOT / "content"
    data_dir: Path = PROJECT_ROOT / "data"
    static_dir: Path = PROJECT_ROOT / "frontend" / "dist"
    serve_static: bool = False
    host: str = "127.0.0.1"
    port: int = 8000
    database_filename: str = "app.db"
    execution_timeout_sec: int = 5
    python_executable: str = sys.executable

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, value: Any) -> list[str]:
        if isinstance(value, list):
            return value
        if isinstance(value, str):
            stripped = value.strip()
            if not stripped:
                return []
            if stripped.startswith("["):
                return json.loads(stripped)
            return [part.strip() for part in stripped.split(",") if part.strip()]
        return value

    @property
    def database_url(self) -> str:
        return f"sqlite:///{self.data_dir / self.database_filename}"


settings = Settings()