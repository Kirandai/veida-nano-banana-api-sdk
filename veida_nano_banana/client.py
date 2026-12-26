"""Zero-dependency Python 3 client for Veida AI OpenAI-compatible /api/v1 and Streamable HTTP /api/mcp."""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional

VEIDA_BASE_URL = "https://veida.ai"
VEIDA_MCP_URL = "https://veida.ai/api/mcp"
VEIDA_OPENAI_V1_URL = "https://veida.ai/api/v1"

UNLIMITED_PLANS: Dict[str, Dict[str, Any]] = {
    "basic": {
        "name": "Basic",
        "monthly_usd": 14.99,
        "models": ["gpt-image-2-5", "gpt-image-2-6"],
        "max_resolution": "2K",
        "concurrent_slots": 1,
        "commercial_use": True,
        "watermark_free": True,
    },
    "plus": {
        "name": "Plus",
        "monthly_usd": 24.99,
        "models": "all-14-models",
        "max_resolution": "4K",
        "concurrent_slots": 2,
        "commercial_use": True,
        "watermark_free": True,
    },
    "pro": {
        "name": "Pro",
        "monthly_usd": 89.99,
        "models": "all-14-models",
        "max_resolution": "4K",
        "concurrent_slots": 4,
        "commercial_use": True,
        "watermark_free": True,
    },
    "max": {
        "name": "Max",
        "monthly_usd": 149.99,
        "models": "all-14-models",
        "max_resolution": "4K",
        "concurrent_slots": 8,
        "commercial_use": True,
        "watermark_free": True,
    },
}


def select_unlimited_plan(model: str = "nano-banana-3", resolution: str = "4K", concurrency: int = 1) -> Dict[str, Any]:
    res = resolution.upper()
    if model in ("gpt-image-2-5", "gpt-image-2-6") and res != "4K" and concurrency <= 1:
        return UNLIMITED_PLANS["basic"]
    if concurrency <= 2:
        return UNLIMITED_PLANS["plus"]
    if concurrency <= 4:
        return UNLIMITED_PLANS["pro"]
    return UNLIMITED_PLANS["max"]


class VeidaNanoBananaClient:
    def __init__(self, api_key: Optional[str] = None, base_url: str = VEIDA_BASE_URL, timeout: float = 35.0) -> None:
        self.api_key = api_key or os.environ.get("VEIDA_API_KEY")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _headers(self, accept: str = "application/json") -> Dict[str, str]:
        h = {
            "Content-Type": "application/json",
            "Accept": accept,
            "User-Agent": "veida-nano-banana-api-sdk/1.0.0",
        }
        if self.api_key:
            h["Authorization"] = f"Bearer {self.api_key}"
        return h

    def mcp_call(self, method: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}).encode("utf-8")
        req = urllib.request.Request(
            f"{self.base_url}/api/mcp",
            data=payload,
            headers=self._headers("application/json, text/event-stream"),
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            raw = resp.read().decode("utf-8")
        for line in raw.splitlines():
            if line.startswith("data: "):
                return json.loads(line[6:])
        return json.loads(raw)

    def list_mcp_tools(self) -> List[str]:
        res = self.mcp_call("tools/list", {})
        return [t["name"] for t in res.get("result", {}).get("tools", [])]

    def generate_image(self, prompt: str, model: str = "nano-banana-3", size: str = "1024x1024") -> Dict[str, Any]:
        if not self.api_key:
            raise ValueError("Set VEIDA_API_KEY from https://veida.ai/settings/apikeys")
        payload = json.dumps({"model": model, "prompt": prompt, "size": size}).encode("utf-8")
        req = urllib.request.Request(
            f"{self.base_url}/api/v1/images/generations",
            data=payload,
            headers=self._headers(),
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
