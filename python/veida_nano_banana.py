"""Zero-dependency Python 3 client for Veida AI Nano Banana API & Hosted MCP."""
import json
import os
import urllib.request

DEFAULT_BASE_URL = "https://veida.ai/api/v1"
DEFAULT_MCP_URL = "https://veida.ai/api/mcp"


def list_mcp_tools(mcp_url: str = DEFAULT_MCP_URL) -> dict:
    payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}}).encode()
    req = urllib.request.Request(
        mcp_url,
        data=payload,
        headers={"Content-Type": "application/json", "Accept": "application/json, text/event-stream"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        raw = resp.read().decode("utf-8")
    for line in raw.splitlines():
        if line.startswith("data:"):
            return json.loads(line[5:].strip())
    return json.loads(raw)


def generate_image(prompt: str, model: str = "nano-banana-3", size: str = "1024x1024", api_key: str = "") -> dict:
    key = api_key or os.environ.get("VEIDA_API_KEY", "")
    if not key:
        raise ValueError("VEIDA_API_KEY is required")
    payload = json.dumps({"model": model, "prompt": prompt, "size": size}).encode()
    req = urllib.request.Request(
        f"{DEFAULT_BASE_URL}/images/generations",
        data=payload,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {key}"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))
