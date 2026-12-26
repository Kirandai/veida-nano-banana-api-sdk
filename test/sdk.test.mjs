import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import { VeidaNanoBananaClient, NANO_BANANA_MODELS } from "../index.mjs";

test("buildImageRequest validates prompt and shapes payload", () => {
  const c = new VeidaNanoBananaClient({ apiKey: "test-key" });
  assert.throws(() => c.buildImageRequest({ prompt: "   " }), /prompt is required/);
  const req = c.buildImageRequest({ prompt: "pixel art knight sprite sheet", model: "nano-banana-3", size: "1024x1024" });
  assert.equal(req.model, "nano-banana-3");
  assert.equal(req.prompt, "pixel art knight sprite sheet");
  assert.ok(NANO_BANANA_MODELS.includes("nano-banana-3"));
});

test("bundled OpenAPI 3.1 spec is valid JSON with paths", () => {
  const spec = JSON.parse(fs.readFileSync(new URL("../openapi/veida-v1.openapi.json", import.meta.url), "utf8"));
  assert.ok(spec.openapi && spec.paths && Object.keys(spec.paths).length > 0);
});

test("live unauthenticated MCP tools/list handshake on https://veida.ai/api/mcp", async () => {
  const c = new VeidaNanoBananaClient();
  const res = await c.listMcpTools();
  const names = (res?.result?.tools || []).map((t) => t.name);
  assert.ok(names.includes("list_veida_models"), "expected list_veida_models in " + JSON.stringify(names));
  assert.ok(names.includes("generate_veida_image"), "expected generate_veida_image in " + JSON.stringify(names));
});
