from __future__ import annotations
import json
from dataclasses import dataclass
import requests

@dataclass
class OpenAICompatibleProvider:
    """Provider for MiMo or any OpenAI-compatible chat-completions endpoint."""
    base_url: str
    api_key: str
    model: str
    timeout: int = 90
    name: str = "openai-compatible"

    def __post_init__(self) -> None:
        if not self.base_url:
            raise ValueError("base_url is required for openai-compatible provider")
        if not self.api_key:
            raise ValueError("api_key is required for openai-compatible provider")
        if not self.model:
            raise ValueError("model is required for openai-compatible provider")

    def generate(self, prompt: str, *, system: str = "", temperature: float = 0.2) -> str:
        url = self.base_url.rstrip("/") + "/chat/completions"
        messages = []
        if system:
            messages.append({"role": "system", "content": system})
        messages.append({"role": "user", "content": prompt})
        payload = {"model": self.model, "messages": messages, "temperature": temperature}
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        response = requests.post(url, headers=headers, data=json.dumps(payload), timeout=self.timeout)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]
