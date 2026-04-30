from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


def load_dotenv(path: str | Path = ".env") -> None:
    """Tiny .env loader. Existing environment variables are not overwritten."""
    env_path = Path(path)
    if not env_path.exists():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


@dataclass(frozen=True)
class Settings:
    provider: str = "mock"
    base_url: str = ""
    api_key: str = ""
    model: str = ""
    request_timeout: int = 90

    @classmethod
    def from_env(cls) -> "Settings":
        load_dotenv()
        return cls(
            provider=os.getenv("MIMOFORGE_PROVIDER", "mock").strip() or "mock",
            base_url=os.getenv("MIMOFORGE_BASE_URL", "").strip(),
            api_key=os.getenv("MIMOFORGE_API_KEY", "").strip(),
            model=os.getenv("MIMOFORGE_MODEL", "").strip(),
            request_timeout=int(os.getenv("MIMOFORGE_TIMEOUT", "90")),
        )
