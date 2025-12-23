from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import torch
import base64
from io import BytesIO

# Import module trực tiếp (không dùng relative import)
from model import load_model, set_sampler
from schemas import GenerateRequest
from translator import translate_to_english

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

print("🚀 Loading model with LoRA checkpoint...")
pipe = load_model()
print("✅ Model loaded successfully!")

@app.get("/")
def root():
    return {"message": "Backend API is running"}

@app.post("/api/generate")
def generate(req: GenerateRequest):
    """
    Generate image using Stable Diffusion XL with LoRA

    Args:
        req: GenerateRequest with prompt, steps, guidance, seed, etc.

    Returns:
        JSON with:
        - images: [{ image_url, meta }, ...]
        - image_url/meta (backward compatible when count == 1)
    """
    # Translate prompt to English for the diffusion model
    prompt = translate_to_english(req.prompt)
    negative_prompt = translate_to_english(req.negative) if req.negative else ""

    # Clamp count for safety (UI supports up to 4)
    count = int(req.count or 1)
    if count < 1:
        count = 1
    if count > 4:
        count = 4

    # Generate seed if not provided
    if req.seed is None:
        req.seed = int(torch.seed())

    device = "cuda" if torch.cuda.is_available() else "cpu"
    seeds = [int(req.seed) + i for i in range(count)]
    generators = [torch.Generator(device).manual_seed(s) for s in seeds]

    # Optional: switch sampler per request
    if req.sampler:
        set_sampler(pipe, req.sampler)

    result = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt,
        num_inference_steps=req.steps,
        guidance_scale=req.guidance,
        width=req.width,
        height=req.height,
        num_images_per_prompt=count,
        generator=generators
    )

    images = []
    for i, image in enumerate(result.images):
        buffer = BytesIO()
        image.save(buffer, format="PNG")
        img_base64 = base64.b64encode(buffer.getvalue()).decode()
        images.append(
            {
                "image_url": f"data:image/png;base64,{img_base64}",
                "meta": {
                    "seed": seeds[i],
                    "steps": req.steps,
                    "guidance": req.guidance,
                    "width": req.width,
                    "height": req.height,
                    "sampler": req.sampler,
                    "original_prompt": req.prompt,
                    "translated_prompt": prompt,
                },
            }
        )

    payload = {
        "images": images,
        "meta": {
            "seeds": seeds,
            "count": count,
            "steps": req.steps,
            "guidance": req.guidance,
            "width": req.width,
            "height": req.height,
            "sampler": req.sampler,
            "original_prompt": req.prompt,
            "translated_prompt": prompt,
        },
    }

    # Backward compatibility for older frontend
    if count == 1:
        payload["image_url"] = images[0]["image_url"]
        payload["meta"] = images[0]["meta"]

    return payload
