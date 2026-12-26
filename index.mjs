/**
 * Zero-dependency Node.js SDK for Veida AI Nano Banana API (/api/v1) & Hosted Streamable HTTP MCP (/api/mcp).
 * Official docs: https://veida.ai/image/nano-banana-api · https://veida.ai/mcp
 */
export const DEFAULT_BASE_URL = "https://veida.ai/api/v1";
export const DEFAULT_MCP_URL = "https://veida.ai/api/mcp";

export const NANO_BANANA_MODELS = [
  "nano-banana-3",
  "nano-banana-2",
  "nano-banana-pro",
  "nano-banana-2-lite",
  "nano-banana",
  "gpt-image-2-6",
  "gpt-image-2-5",
  "seedream-5-5"
];

export class VeidaNanoBananaClient {
  constructor({ apiKey = process.env.VEIDA_API_KEY || "", baseUrl = DEFAULT_BASE_URL, mcpUrl = DEFAULT_MCP_URL, fetchImpl = globalThis.fetch } = {}) {
    this.apiKey = apiKey;
    this.baseUrl = baseUrl.replace(/\/+$/, "");
    this.mcpUrl = mcpUrl;
    this.fetch = fetchImpl;
  }

  buildHeaders(extra = {}) {
    const headers = { "Content-Type": "application/json", ...extra };
    if (this.apiKey) headers.Authorization = `Bearer ${this.apiKey}`;
    return headers;
  }

  buildImageRequest({ prompt, model = "nano-banana-3", size = "1024x1024", aspect_ratio, resolution, image_url } = {}) {
    if (!prompt || typeof prompt !== "string" || !prompt.trim()) {
      throw new Error("prompt is required");
    }
    const body = { model, prompt: prompt.trim() };
    if (size) body.size = size;
    if (aspect_ratio) body.aspect_ratio = aspect_ratio;
    if (resolution) body.resolution = resolution;
    if (image_url) body.image_url = image_url;
    return body;
  }

  async generateImage(options) {
    if (!this.apiKey) throw new Error("VEIDA_API_KEY is required for /api/v1/images/generations");
    const body = this.buildImageRequest(options);
    const res = await this.fetch(`${this.baseUrl}/images/generations`, {
      method: "POST",
      headers: this.buildHeaders(),
      body: JSON.stringify(body)
    });
    const text = await res.text();
    let data;
    try { data = JSON.parse(text); } catch { data = { raw: text }; }
    if (!res.ok) {
      const err = new Error(`Veida API HTTP ${res.status}: ${data?.error?.message || text.slice(0, 200)}`);
      err.status = res.status;
      err.body = data;
      throw err;
    }
    return data;
  }

  async listMcpTools() {
    const res = await this.fetch(this.mcpUrl, {
      method: "POST",
      headers: this.buildHeaders({ Accept: "application/json, text/event-stream" }),
      body: JSON.stringify({ jsonrpc: "2.0", id: 1, method: "tools/list", params: {} })
    });
    const text = await res.text();
    if (!res.ok) throw new Error(`MCP HTTP ${res.status}: ${text.slice(0, 200)}`);
    const jsonLine = text.split("\n").find(l => l.startsWith("data:"))?.slice(5).trim() || text.trim();
    return JSON.parse(jsonLine);
  }
}

export default VeidaNanoBananaClient;
