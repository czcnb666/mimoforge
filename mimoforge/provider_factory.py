from __future__ import annotations
from mimoforge.config import Settings
from mimoforge.providers.mock_provider import MockProvider
from mimoforge.providers.openai_compatible import OpenAICompatibleProvider

def build_provider(settings: Settings, override: str | None = None):
    provider_name = (override or settings.provider or "mock").lower().strip()
    if provider_name == "mock":
        return MockProvider()
    if provider_name in {"openai-compatible", "openai_compatible", "mimo"}:
        return OpenAICompatibleProvider(
            base_url=settings.base_url,
            api_key=settings.api_key,
            model=settings.model,
            timeout=settings.request_timeout,
        )
    raise ValueError(f"Unknown provider: {provider_name}")
