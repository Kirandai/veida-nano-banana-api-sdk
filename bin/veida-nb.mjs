#!/usr/bin/env node
import { VeidaNanoBananaClient, NANO_BANANA_MODELS } from "../index.mjs";

const [cmd, ...args] = process.argv.slice(2);
const client = new VeidaNanoBananaClient();

if (!cmd || cmd === "--help" || cmd === "-h") {
  console.log(`veida-nb — CLI for Veida AI Nano Banana API & Hosted MCP
Usage:
  veida-nb models                     List flagship models
  veida-nb mcp-tools                  Discover live tools from https://veida.ai/api/mcp
  veida-nb generate "<prompt>" [model] Generate image via /api/v1/images/generations (requires VEIDA_API_KEY)
Docs: https://veida.ai/image/nano-banana-api`);
  process.exit(0);
}

if (cmd === "models") {
  console.log(JSON.stringify(NANO_BANANA_MODELS, null, 2));
} else if (cmd === "mcp-tools") {
  const res = await client.listMcpTools();
  const names = (res?.result?.tools || []).map(t => ({ name: t.name, title: t.title }));
  console.log(JSON.stringify(names, null, 2));
} else if (cmd === "generate") {
  const [prompt, model = "nano-banana-3"] = args;
  const out = await client.generateImage({ prompt, model });
  console.log(JSON.stringify(out, null, 2));
} else {
  console.error("Unknown command:", cmd);
  process.exit(2);
}
