/**
 * Claude photo check: does a submitted photo show the right building or artwork?
 *
 * Claude sees the page's existing photos (from Wikimedia Commons and earlier
 * approved uploads) and the submitted photo, and answers pass or fail with a
 * reason. "Not sure" counts as fail, so a person always looks at it.
 */
import Anthropic from "@anthropic-ai/sdk";
import { Buffer } from "node:buffer";
import type { Env } from "./index";
import { getSubject } from "./subjects";

export interface CheckResult {
  verdict: "pass" | "fail";
  confidence: number;
  reason: string;
  shows_people: boolean;
  model: string;
}

const MAX_REFERENCES = 5;
const OK_TYPES = ["image/jpeg", "image/png", "image/gif", "image/webp"] as const;
type ImgType = (typeof OK_TYPES)[number];

const SCHEMA = {
  type: "object",
  properties: {
    verdict: { type: "string", enum: ["pass", "fail", "unsure"] },
    confidence: { type: "number" },
    reason: { type: "string" },
    shows_people: { type: "boolean" },
  },
  required: ["verdict", "confidence", "reason", "shows_people"],
  additionalProperties: false,
};

const SYSTEM = `You review visitor photographs submitted to an architectural guide to Curtin University's Bentley campus in Perth, Western Australia. Each guide page covers one building or one public artwork.

You will see reference photographs of the page's subject, then one submitted photograph. Decide whether the submitted photograph shows that same subject.

- "pass": the subject is clearly the same building or artwork as in the references (any angle, season, lighting or detail view is fine, as long as distinctive features match).
- "fail": it shows a different building or artwork, is not a photograph of the subject at all, is too blurred or dark to identify, or is unsuitable for a public guide (offensive content, or a person as the main subject).
- "unsure": you cannot tell, for example because the references show a different side of the building. Say what would settle it.

If there are no reference photographs, judge from the written description and say so in the reason.
Set shows_people to true if any person is identifiable in the submitted photo.
Keep the reason to one or two plain sentences naming the features you compared. confidence is from 0 to 1.`;

export async function checkWithClaude(env: Env, row: Record<string, any>): Promise<CheckResult> {
  const model = env.CLAUDE_MODEL || "claude-opus-5-5";
  if (!env.ANTHROPIC_API_KEY) return { verdict: "fail", confidence: 0, reason: "Claude check is not set up (no ANTHROPIC_API_KEY).", shows_people: false, model };

  const subject = await getSubject(env, row.kind, row.subject);
  if (!subject) return { verdict: "fail", confidence: 0, reason: "This page no longer exists on the site.", shows_people: false, model };

  // References: the page's own photos first, then earlier approved uploads.
  const refs: { type: ImgType; data: string; label: string }[] = [];
  for (const url of (subject.photos || []).slice(0, MAX_REFERENCES)) {
    const img = await fetchImage(url);
    if (img) refs.push({ ...img, label: "Reference photo from the guide page" });
  }
  if (refs.length < MAX_REFERENCES) {
    const approved = await env.DB.prepare(
      "SELECT id FROM photos WHERE kind = ? AND subject = ? AND bucket = 'approved' AND id != ? ORDER BY decided_at DESC LIMIT ?",
    ).bind(row.kind, row.subject, row.id, MAX_REFERENCES - refs.length).all<{ id: string }>();
    for (const a of approved.results) {
      const obj = await env.PHOTOS.get(`display/${a.id}.jpg`);
      if (obj) refs.push({ type: "image/jpeg", data: Buffer.from(await obj.arrayBuffer()).toString("base64"), label: "Reference photo previously approved" });
    }
  }
  const cand = await env.PHOTOS.get(`display/${row.id}.jpg`);
  if (!cand) return { verdict: "fail", confidence: 0, reason: "The submitted file is missing from storage.", shows_people: false, model };

  const label = row.kind === "building" ? `Building ${row.subject}: ${subject.name}` : `Artwork: ${subject.name}`;
  const content: Anthropic.Beta.BetaContentBlockParam[] = [
    { type: "text", text: `Subject: ${label}\nDescription: ${subject.desc || "(none)"}\nReference photographs: ${refs.length}` },
  ];
  refs.forEach((r, i) => {
    content.push({ type: "text", text: `Reference ${i + 1} (${r.label}):` });
    content.push({ type: "image", source: { type: "base64", media_type: r.type, data: r.data } });
  });
  content.push({ type: "text", text: "Submitted photograph:" });
  content.push({ type: "image", source: { type: "base64", media_type: "image/jpeg", data: Buffer.from(await cand.arrayBuffer()).toString("base64") } });

  const client = new Anthropic({ apiKey: env.ANTHROPIC_API_KEY });
  let response: Anthropic.Beta.BetaMessage;
  try {
    response = await client.beta.messages.create({
      model,
      max_tokens: 16000,
      betas: ["server-side-fallback-2026-07-01"],
      fallbacks: "default",
      output_config: { effort: "medium", format: { type: "json_schema", schema: SCHEMA } },
      system: SYSTEM,
      messages: [{ role: "user", content }],
    });
  } catch (err) {
    if (err instanceof Anthropic.RateLimitError) return failed(model, "Claude is rate limited just now. Try the check again in a minute.");
    if (err instanceof Anthropic.APIError) return failed(model, `Claude API error ${err.status ?? ""}: ${err.message}`);
    throw err;
  }

  if (response.stop_reason === "refusal") return failed(response.model, "Claude declined to assess this photo; please review it yourself.");
  const textBlock = response.content.find((b) => b.type === "text");
  if (!textBlock || textBlock.type !== "text") return failed(response.model, "Claude gave no answer.");
  try {
    const out = JSON.parse(textBlock.text) as { verdict: string; confidence: number; reason: string; shows_people: boolean };
    const verdict = out.verdict === "pass" ? "pass" : "fail";
    const reason = out.verdict === "unsure" ? `Unsure: ${out.reason}` : out.reason;
    return { verdict, confidence: Math.max(0, Math.min(1, out.confidence)), reason, shows_people: !!out.shows_people, model: response.model };
  } catch {
    return failed(response.model, "Claude's answer could not be read.");
  }
}

function failed(model: string, reason: string): CheckResult {
  return { verdict: "fail", confidence: 0, reason, shows_people: false, model };
}

async function fetchImage(url: string): Promise<{ type: ImgType; data: string } | null> {
  try {
    const res = await fetch(url, { headers: { "User-Agent": "BentleyBuiltPhotoCheck/1.0" }, cf: { cacheTtl: 86400 } });
    if (!res.ok) return null;
    const type = (res.headers.get("Content-Type") || "").split(";")[0].trim() as ImgType;
    if (!OK_TYPES.includes(type)) return null;
    const buf = await res.arrayBuffer();
    if (buf.byteLength > 4_500_000) return null;
    return { type, data: Buffer.from(buf).toString("base64") };
  } catch {
    return null;
  }
}
