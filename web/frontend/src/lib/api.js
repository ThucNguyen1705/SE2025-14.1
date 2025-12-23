export const API_BASE = "http://localhost:8000"; // Backend FastAPI server

export async function enhancePrompt(prompt) {
  if (!API_BASE) {
    return `${prompt}, highly detailed, sharp focus, best quality`;
  }
  // Optional: Add prompt enhancement logic here if needed
  return `${prompt}, highly detailed, sharp focus, best quality`;
}

export async function generateImage(prompt, opts) {
  if (!API_BASE) {
    const seed = opts.seed ?? Math.floor(Math.random() * 999999);
    const count = Math.max(1, Math.min(4, Number(opts.count || 1)));
    const images = Array.from({ length: count }, (_, i) => ({
      url: `https://picsum.photos/seed/${seed + i}/1024/1024`,
      meta: { seed: seed + i }
    }));
    return { images };
  }
  
  const size = opts.size || opts.aspectRatio;
  const [width, height] = size ? String(size).split('x').map(Number) : [1024, 1024];
  const count = Math.max(1, Math.min(4, Number(opts.count || 1)));
  
  const r = await fetch(`${API_BASE}/api/generate`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      prompt,
      negative: opts.negative || "",
      count,
      steps: opts.steps || 25,
      guidance: opts.guidance || 6.5,
      seed: opts.seed || null,
      width: width || 1024,
      height: height || 1024,
      sampler: opts.sampler || null
    })
  });
  
  if (!r.ok) throw new Error(await r.text());
  const j = await r.json();

  // Normalize response shape
  if (Array.isArray(j.images)) {
    return {
      images: j.images.map((it) => ({ url: it.image_url, meta: it.meta }))
    };
  }

  // Backward compatibility (single image)
  return { images: [{ url: j.image_url, meta: j.meta }] };
}
