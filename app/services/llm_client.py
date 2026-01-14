import json
from typing import Any, Dict, List

import httpx


class LLMClientError(RuntimeError):
    pass


class OpenAICompatibleClient:
    """
    OpenAI-compatible клиент через /chat/completions.
    Мы просим модель вернуть JSON и затем парсим его.
    """

    def __init__(self, base_url: str, api_key: str, model: str, timeout_s: float = 60.0):
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.model = model
        self.timeout_s = timeout_s

    def _headers(self) -> Dict[str, str]:
        h = {"Content-Type": "application/json"}
        if self.api_key:
            h["Authorization"] = f"Bearer {self.api_key}"
        return h

    async def chat_json(
        self,
        messages: List[Dict[str, str]],
        temperature: float = 0.2,
        max_tokens: int = 900,
    ) -> Dict[str, Any]:
        url = f"{self.base_url}/chat/completions"

        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens,
        }

        async with httpx.AsyncClient(timeout=self.timeout_s) as client:
            r = await client.post(url, headers=self._headers(), json=payload)

        if r.status_code >= 400:
            raise LLMClientError(f"LLM HTTP {r.status_code}: {r.text}")

        data = r.json()

        try:
            content = data["choices"][0]["message"]["content"]
        except Exception as e:
            raise LLMClientError(f"Unexpected response format: {data}") from e

        try:
            return json.loads(content)
        except Exception as e:
            raise LLMClientError("Model did not return valid JSON. Raw content:\n" + content) from e