export const API_BASE = ""; // "" = mock để chạy ngay. Gắn backend thật: "http://localhost:8000"

export async function enhancePrompt(prompt) {
  if (!API_BASE) {
    return `${prompt}, highly detailed, sharp focus, best quality`;
  }
  const r = await fetch(`${API_BASE}/api/enhance`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ prompt })
  });
  if (!r.ok) return prompt;
  const j = await r.json();
  return j?.prompt ?? prompt;
}

export async function generateImage(prompt, opts) {
  if (!API_BASE) {
    const seed = opts.seed ?? Math.floor(Math.random() * 999999);
    return { url: `https://picsum.photos/seed/${seed}/1024/1024`, meta: { seed } };
  }
  const r = await fetch(`${API_BASE}/api/generate`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      prompt,
      negative: opts.negative,
      model: opts.model,
      sampler: opts.sampler,
      steps: opts.steps,
      guidance: opts.guidance,
      seed: opts.seed,
      size: opts.size
    })
  });
  if (!r.ok) throw new Error(await r.text());
  const j = await r.json();
  return { url: j.image_url, meta: j.meta };
}
