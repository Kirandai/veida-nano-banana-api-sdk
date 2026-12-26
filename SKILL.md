---
name: veida-nano-banana-api
description: Call Veida AI Nano Banana API (/api/v1) and hosted Streamable HTTP MCP (https://veida.ai/api/mcp) for unlimited multi-model AI image generation and photo editing up to 4K.
---

# Veida AI — Nano Banana API & Hosted MCP Skill

Unlimited free AI image generator. Sign in with Google to make pictures and edit your own photos on Veida AI Image v1 with no limit and no card.

Use this skill when generating or editing images through the [Nano Banana API](https://veida.ai/image/nano-banana-api) and Veida AI hosted MCP server (`https://veida.ai/api/mcp`).

## Hosted Streamable HTTP MCP Configuration

```json
{
  "mcpServers": {
    "veida": {
      "url": "https://veida.ai/api/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_VEIDA_API_KEY"
      }
    }
  }
}
```

## Endpoints

- Nano Banana API guide: https://veida.ai/image/nano-banana-api
- OpenAPI 3.1 specification: https://veida.ai/api/v1/openapi.json
- Hosted MCP endpoint: https://veida.ai/api/mcp
- Pricing & unlimited plans: https://veida.ai/pricing
