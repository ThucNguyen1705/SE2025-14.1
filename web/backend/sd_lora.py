import torch
import io
from diffusers import StableDiffusionXLPipeline

BASE_MODEL = "stabilityai/stable-diffusion-xl-base-1.0"
LORA_PATH = "checkpoint-71000"

print("Loading SDXL base model...")
pipe = StableDiffusionXLPipeline.from_pretrained(
    BASE_MODEL,
    torch_dtype=torch.float16,
    variant="fp16"
)

print("🎯 Loading LoRA...")
pipe.load_lora_weights(LORA_PATH)

pipe.to("cuda")
pipe.enable_xformers_memory_efficient_attention()

def generate_image(prompt: str, steps: int = 25, guidance: float = 6.5):
    image = pipe(
        prompt=prompt,
        num_inference_steps=steps,
        guidance_scale=guidance
    ).images[0]

    buf = io.BytesIO()
    image.save(buf, format="PNG")
    buf.seek(0)

    return buf
