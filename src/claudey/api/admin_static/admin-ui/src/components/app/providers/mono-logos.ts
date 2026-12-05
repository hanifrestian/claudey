/**
 * Provider logos drawn in a single colour (currentColor). An <img> paints
 * them black, so dark mode inverts them (see .provider-logo-mono in
 * globals.css). tests/contracts/test_mono_logos.py rebuilds this list from
 * the SVG files and fails when it drifts.
 */
export const MONO_LOGO_IDS: ReadonlySet<string> = new Set([
  "anthropic",
  "github_models",
  "groq",
  "kilo",
  "llamacpp",
  "lmstudio",
  "ollama",
  "ollama_cloud",
  "openai",
  "opencode",
  "opencode_go",
  "routeway",
  "scaleway",
  "vercel",
  "wafer",
]);
