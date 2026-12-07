#!/usr/bin/env node
/**
 * Replay the admin page's "Check with Claude" on your own computer, with the
 * same prompt, images and settings as the Worker, so you can compare answers.
 *
 *   node scripts/claude-debug.mjs <photo-id | bundle.json> [--api] [--claude-code] [--worker URL] [--out DIR]
 *
 * <photo-id>     fetch the bundle from the local Worker (`npx wrangler dev`, DEV_ADMIN=1)
 * <bundle.json>  a bundle downloaded from the admin page ("Debug" > "Download bundle"), local or live
 *
 * It always unpacks the bundle into debug/<photo-id>/:
 *   prompt.md          the prompt as text, for Claude Desktop or Claude Code (attach the images)
 *   reference-N.*, submitted.jpg   the images, in the order Claude sees them
 *   request.json       the exact API body, with images replaced by file names
 *   cloud-result.json  what the Worker last stored for this photo
 *
 * --api          send the exact same API request (needs ANTHROPIC_API_KEY, from the environment or .dev.vars)
 * --claude-code  ask the `claude` CLI (Claude Code) to do the check on the files
 * --worker URL   Worker to fetch from (default http://localhost:8787)
 */
import { readFileSync, writeFileSync, mkdirSync, existsSync } from "node:fs";
import { join, resolve, dirname } from "node:path";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const BACKEND = resolve(HERE, "..");
const args = process.argv.slice(2);
const flag = (f) => args.includes(f);
const opt = (f, d) => { const i = args.indexOf(f); return i >= 0 ? args[i + 1] : d; };
const target = args.find((a, i) => !a.startsWith("--") && !["--worker", "--out"].includes(args[i - 1]));
if (!target) {
  console.log(readFileSync(fileURLToPath(import.meta.url), "utf8").split("*/")[0].replace(/^#!.*\n\/\*\*\n?/, "").replace(/^ \* ?/gm, ""));
  process.exit(1);
}

// ---------------------------------------------------------------- get the bundle
let bundle;
if (existsSync(target)) {
  bundle = JSON.parse(readFileSync(target, "utf8"));
} else {
  const worker = opt("--worker", "http://localhost:8787").replace(/\/+$/, "");
  const url = `${worker}/admin/api/photos/${encodeURIComponent(target)}/debug`;
  let res;
  try { res = await fetch(url); } catch (e) {
    die(`Could not reach ${worker}. Is \`npx wrangler dev\` running? (${e.cause?.code || e.message})\nFor the live Worker, download the bundle from the admin page and pass its path instead.`);
  }
  if (!res.ok) die(`${url} answered ${res.status}: ${(await res.text()).slice(0, 200)}`);
  bundle = await res.json();
}
if (bundle.format !== "bentley-claude-debug/1") die("That is not a Claude debug bundle.");
if (bundle.error) die(`The Worker could not build the request: ${bundle.error}`);

const id = bundle.photo.id;
const out = resolve(opt("--out", join(BACKEND, "debug", id)));
mkdirSync(out, { recursive: true });

// ---------------------------------------------------------------- unpack
const request = structuredClone(bundle.request);
let n = 0;
for (const block of request.messages[0].content) {
  if (block.type !== "image") continue;
  const name = bundle.image_names[n++];
  writeFileSync(join(out, name), Buffer.from(block.source.data, "base64"));
  block.source.data = `<${name}>`;
}
writeFileSync(join(out, "prompt.md"), bundle.prompt_markdown);
writeFileSync(join(out, "request.json"), JSON.stringify(request, null, 2));
const p = bundle.photo;
const cloud = p.claude_verdict ? {
  verdict: p.claude_verdict, confidence: p.claude_confidence, reason: p.claude_reason, shows_people: !!p.claude_people,
  view: p.view, quality: p.quality, quality_note: p.quality_note, model: p.claude_model, checked_at: p.checked_at,
} : null;
writeFileSync(join(out, "cloud-result.json"), JSON.stringify(cloud, null, 2));

console.log(`${bundle.label}  (photo ${id})`);
console.log(`Unpacked to ${out}`);
console.log(`  ${bundle.image_names.length} images: ${bundle.image_names.join(", ")}`);
console.log(`  model ${bundle.request.model}, effort ${bundle.request.output_config?.effort}, bundle built ${bundle.built_at}`);
show("Cloud (last stored)", cloud);

// ---------------------------------------------------------------- --api: the exact request
if (flag("--api")) {
  const key = process.env.ANTHROPIC_API_KEY || devVar("ANTHROPIC_API_KEY");
  if (!key) die("--api needs ANTHROPIC_API_KEY, in your environment or in backend/.dev.vars.");
  const { default: Anthropic } = await import("@anthropic-ai/sdk");
  const client = new Anthropic({ apiKey: key });
  console.log("\nCalling the API with the exact cloud request...");
  const t0 = Date.now();
  let response;
  try {
    response = await client.beta.messages.create(bundle.request);
  } catch (e) {
    die(`API error ${e.status ?? ""}: ${e.message}`);
  }
  writeFileSync(join(out, "api-response.json"), JSON.stringify(response, null, 2));
  const r = readCheck(response);
  writeFileSync(join(out, "api-result.json"), JSON.stringify(r, null, 2));
  show(`API, now (${((Date.now() - t0) / 1000).toFixed(1)} s, ${response.usage?.input_tokens} in / ${response.usage?.output_tokens} out tokens, stop ${response.stop_reason})`, r);
  compare(cloud, r);
}

// ---------------------------------------------------------------- --claude-code
if (flag("--claude-code")) {
  const prompt = bundle.prompt_markdown + `\nThe images are files in the current folder (${bundle.image_names.join(", ")}). Read each one with the Read tool, in that order, before you answer. Do not change any files.\n`;
  const base = ["-p", prompt, "--output-format", "json", "--allowedTools", "Read", "--model", bundle.request.model];
  console.log("\nAsking Claude Code (`claude -p`) in the debug folder...");
  // Try the closest match first (its own system prompt replaced, schema enforced); older CLIs lack those flags.
  let run = spawnSync("claude", [...base, "--system-prompt", bundle.system, "--json-schema", JSON.stringify(bundle.schema)], { cwd: out, encoding: "utf8", maxBuffer: 1 << 26 });
  if (run.error) die(`Could not run \`claude\`: ${run.error.message}. Install Claude Code, or use prompt.md in Claude Desktop.`);
  if (run.status !== 0 && /unknown option|unexpected argument/i.test(run.stderr)) {
    console.log("  (this claude CLI has no --system-prompt/--json-schema; using its default system prompt)");
    run = spawnSync("claude", base, { cwd: out, encoding: "utf8", maxBuffer: 1 << 26 });
  }
  writeFileSync(join(out, "claude-code-output.json"), run.stdout || "");
  if (run.status !== 0) die(`claude exited ${run.status}: ${(run.stderr || run.stdout).slice(0, 500)}`);
  let text = run.stdout;
  try { const j = JSON.parse(run.stdout); text = j.structured_output ? JSON.stringify(j.structured_output) : j.result ?? text; } catch {}
  const m = String(text).match(/\{[\s\S]*\}/);
  const r = readCheck({ stop_reason: "end_turn", model: `claude-code/${bundle.request.model}`, content: [{ type: "text", text: m ? m[0] : String(text) }] });
  writeFileSync(join(out, "claude-code-result.json"), JSON.stringify(r, null, 2));
  show("Claude Code, now", r);
  compare(cloud, r);
}

if (!flag("--api") && !flag("--claude-code")) {
  console.log(`
Next:
  Claude Desktop: open the folder (open "${out}"), drag in the images in the order above,
                  then paste prompt.md (pbcopy < "${join(out, "prompt.md")}").
                  Desktop adds its own system prompt and does not enforce the JSON schema, so treat it as a guide.
  Claude Code:    node scripts/claude-debug.mjs ${target} --claude-code
  Exact replay:   node scripts/claude-debug.mjs ${target} --api   (same API call as the Worker; costs a few cents)`);
}

// ---------------------------------------------------------------- helpers
// Mirrors readCheck() in src/claude.ts.
function readCheck(response) {
  const fail = (reason) => ({ verdict: "fail", confidence: 0, reason, shows_people: false, model: response.model, view: null, quality: null, quality_note: "" });
  if (response.stop_reason === "refusal") return fail("Claude declined to assess this photo; please review it yourself.");
  const block = response.content.find((b) => b.type === "text");
  if (!block) return fail("Claude gave no answer.");
  try {
    const o = JSON.parse(block.text);
    const q = Number(o.quality);
    return {
      verdict: o.verdict === "pass" ? "pass" : "fail", raw_verdict: o.verdict,
      confidence: Math.max(0, Math.min(1, o.confidence)), reason: o.verdict === "unsure" ? `Unsure: ${o.reason}` : o.reason,
      shows_people: !!o.shows_people, model: response.model,
      view: o.view === "interior" || o.view === "exterior" ? o.view : null,
      quality: Number.isInteger(q) && q >= 1 && q <= 5 ? q : null, quality_note: String(o.quality_note || ""),
    };
  } catch {
    return fail("Claude's answer could not be read: " + block.text.slice(0, 200));
  }
}
function show(title, r) {
  console.log(`\n${title}:`);
  if (!r) return console.log("  never checked");
  console.log(`  ${r.verdict.toUpperCase()} ${r.confidence != null ? Math.round(r.confidence * 100) + "%" : ""}  ${r.reason}`);
  console.log(`  view ${r.view ?? "?"}, quality ${r.quality ?? "?"}${r.quality_note ? ": " + r.quality_note : ""}${r.shows_people ? "  [identifiable people]" : ""}  (${r.model})`);
}
function compare(a, b) {
  if (!a) return;
  const diff = ["verdict", "view", "quality", "shows_people"].filter((k) => a[k] !== b[k]);
  console.log(diff.length ? `  Differs from cloud in: ${diff.join(", ")}` : "  Same verdict, view, quality and people flag as cloud.");
}
function devVar(name) {
  const f = join(BACKEND, ".dev.vars");
  if (!existsSync(f)) return null;
  const m = readFileSync(f, "utf8").match(new RegExp(`^\\s*${name}\\s*=\\s*"?([^"\\n]+)"?`, "m"));
  return m ? m[1].trim() : null;
}
function die(msg) { console.error(msg); process.exit(1); }
