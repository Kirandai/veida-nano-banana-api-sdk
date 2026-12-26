# veida-nano-banana-api-sdk

Unlimited free AI image generator. Sign in with Google to make pictures and edit your own photos on Veida AI Image v1 with no limit and no card.

Zero-dependency Node.js (ESM) & Python 3 SDK, CLI, grounded OpenAPI 3.1 specification (`openapi/veida-v1.openapi.json`), and portable `SKILL.md` for the [Nano Banana API](https://veida.ai/image/nano-banana-api) and Veida AI hosted Streamable HTTP MCP server (`https://veida.ai/api/mcp`).

Paid unlimited plans on [Veida AI](https://veida.ai/) start at $14.99/mo (Basic: unlimited GPT Image 2.5 and GPT Image 2.6 up to 2K) and $24.99/mo (Plus, Pro, Max: unlimited generation and photo editing across all 14 models up to 4K with no monthly image cap).

## Quick Start (Node.js 18+, Zero Dependencies)

```js
import { VeidaNanoBananaClient } from "./index.mjs";

const client = new VeidaNanoBananaClient({ apiKey: process.env.VEIDA_API_KEY });

// 1. Discover live MCP tools without authentication
const tools = await client.listMcpTools();
console.log(tools.result.tools.map((t) => t.name));

// 2. Generate with the Nano Banana API
const result = await client.generateImage({
  model: "nano-banana-3",
  prompt: "Isometric architectural studio render, warm daylight, clean lines",
  size: "1024x1024"
});
console.log(result);
```

See the full [Nano Banana API](https://veida.ai/image/nano-banana-api) reference for supported aspect ratios, resolutions (1K / 2K / 4K), and multi-model routing.

## Quick Start (Python 3, Zero Dependencies)

```python
from python.veida_nano_banana import list_mcp_tools, generate_image

print([t["name"] for t in list_mcp_tools()["result"]["tools"]])
```

## CLI & Live Smoke Test

```bash
node ./bin/veida-nb.mjs models
node ./bin/veida-nb.mjs mcp-tools
npm test
```

## Hosted Streamable HTTP MCP (Claude Code, Cursor, Codex, ChatGPT)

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

## Official Model, API & Multilingual Links

### Core & Plans
- [Nano Banana API](https://veida.ai/image/nano-banana-api)
- https://veida.ai/
- https://veida.ai/pricing
- https://veida.ai/image
- https://veida.ai/mcp
- https://veida.ai/api/mcp
- https://veida.ai/api/v1/openapi.json
- https://veida.ai/llms.txt

### Flagship Unlimited Image Models
- https://veida.ai/image/nano-banana-3
- https://veida.ai/image/gpt-image-2-6
- https://veida.ai/image/seedream-5-5
- https://veida.ai/image/gpt-image-2-5
- https://veida.ai/image/chatgpt-image-generator
- https://veida.ai/image/chatgpt-image-editor
- https://veida.ai/image/bulk-image-generator

### Specialized Production Workflows
- https://veida.ai/image/ai-pixel-art-generator
- https://veida.ai/image/ai-sprite-sheet-generator
- https://veida.ai/image/ai-texture-generator
- https://veida.ai/image/ai-manga-generator
- https://veida.ai/image/ai-visual-novel-generator
- https://veida.ai/image/ai-architectural-rendering
- https://veida.ai/image/3d-floor-plan-rendering
- https://veida.ai/image/ai-inpainting
- https://veida.ai/image/ai-photo-retouching
- https://veida.ai/image/ai-ad-creative-generator
- https://veida.ai/image/ai-fashion-photography
- https://veida.ai/image/ai-angle-changer

### Multilingual Model Guides (KO / PT / TR)
- https://veida.ai/ko/image/seedream-5-5
- https://veida.ai/pt/image/gpt-image-2-6
- https://veida.ai/pt/image/seedream-5-5
- https://veida.ai/tr/image/gpt-image-2-6
- https://veida.ai/tr/image/seedream-5-5

### Documentation & Registry Mirrors
- https://search.opentofu.org/module/kirandai/mcp/veida/latest
- https://tangled.org/strings/veida.peopleandplanet.id/3n5lgzqyzcs2k
- https://veidaai.documentationai.com/mcp-server
- https://discoverlaunches.com/makers/veida

## License

MIT
