import torch
from diffusers import (
    StableDiffusionPipeline,
    StableDiffusionXLPipeline,
    EulerAncestralDiscreteScheduler,
    DPMSolverMultistepScheduler,
    HeunDiscreteScheduler,
    LCMScheduler,
)
import os

MODEL_ID = "stabilityai/stable-diffusion-xl-base-1.0"

_BACKEND_DIR = os.path.dirname(os.path.abspath(__file__))
LORA_PATH = os.path.join(_BACKEND_DIR, "checkpoint-71000", "pytorch_lora_weights.safetensors")

pipe = None


def _normalize_sampler_name(name: str) -> str:
    name = (name or "").strip().lower()
    name = name.replace("+", "p").replace("++", "pp")
    name = name.replace("—", "-").replace("–", "-")
    name = " ".join(name.split())
    return name


_SAMPLER_ALIASES = {
    # Euler a
    "euler a": "euler_a",
    "euler-a": "euler_a",
    "euler_ancestral": "euler_a",
    "euler ancestral": "euler_a",
    "euler_ancestral_discrete": "euler_a",
    "euler_ancestral_discrete_scheduler": "euler_a",
    "eulera": "euler_a",
    # DPM++ 2M
    "dpm++ 2m": "dpmpp_2m",
    "dpmpp 2m": "dpmpp_2m",
    "dpmpp_2m": "dpmpp_2m",
    "dpmpp-2m": "dpmpp_2m",
    "dpmsolvermultistep": "dpmpp_2m",
    "dpmsolver multistep": "dpmpp_2m",
    "dpm solver multistep": "dpmpp_2m",
    # DPM++ SDE Karras
    "dpm++ sde karras": "dpmpp_sde_karras",
    "dpmpp sde karras": "dpmpp_sde_karras",
    "dpmpp_sde_karras": "dpmpp_sde_karras",     
    "dpmpp-sde-karras": "dpmpp_sde_karras",
    # Heun
    "heun": "heun",
    "heun_discrete": "heun",
    "heun discrete": "heun",
    # LCM
    "lcm": "lcm",
    "lcm_scheduler": "lcm",
}


def set_sampler(pipeline, sampler: str):
    """Switch diffusers sampler by replacing pipeline.scheduler.

    Supported sampler values (case-insensitive):
    - Euler a (EulerAncestralDiscreteScheduler)
    - DPM++ 2M (DPMSolverMultistepScheduler)
    - DPM++ SDE Karras (DPMSolverMultistepScheduler configured for SDE + Karras)
    - Heun (HeunDiscreteScheduler)
    - LCM (LCMScheduler)

    Returns the canonical sampler key: one of {"euler_a", "dpmpp_2m", "dpmpp_sde_karras", "heun", "lcm"}.
    """
    if sampler is None or str(sampler).strip() == "":
        return None

    normalized = _normalize_sampler_name(str(sampler))
    key = _SAMPLER_ALIASES.get(normalized, normalized)

    if not hasattr(pipeline, "scheduler") or pipeline.scheduler is None:
        raise ValueError("Pipeline has no scheduler to replace")

    config = getattr(pipeline.scheduler, "config", None)
    if config is None:
        raise ValueError("Pipeline scheduler has no config; cannot switch sampler")

    if key == "euler_a":
        pipeline.scheduler = EulerAncestralDiscreteScheduler.from_config(config)
    elif key == "dpmpp_2m":
        # Diffusers uses DPMSolverMultistepScheduler for DPM++ 2M.
        pipeline.scheduler = DPMSolverMultistepScheduler.from_config(config)
    elif key == "dpmpp_sde_karras":
        # Try configure DPMSolverMultistepScheduler for SDE + Karras sigmas.
        # Fallback to default config if diffusers version doesn't support these kwargs.
        try:
            pipeline.scheduler = DPMSolverMultistepScheduler.from_config(
                config,
                algorithm_type="sde-dpmsolver++",
                use_karras_sigmas=True,
            )
        except TypeError:
            pipeline.scheduler = DPMSolverMultistepScheduler.from_config(config)
    elif key == "heun":
        pipeline.scheduler = HeunDiscreteScheduler.from_config(config)
    elif key == "lcm":
        pipeline.scheduler = LCMScheduler.from_config(config)
    else:
        raise ValueError(
            f"Unknown sampler '{sampler}'. Supported: Euler a, DPM++ 2M, DPM++ SDE Karras, Heun, LCM"
        )

    return key

def load_model():
    global pipe
    if pipe is not None:
        return pipe

    # Detect device
    device = "cuda" if torch.cuda.is_available() else "cpu"
    dtype = torch.float16 if device == "cuda" else torch.float32

    print(f"🚀 Loading model on {device}")
    print(f"📦 Model ID: {MODEL_ID}")
    print(f"🎯 LoRA path: {LORA_PATH}")

    # Load base model
    pipe = StableDiffusionXLPipeline.from_pretrained(
        MODEL_ID,
        torch_dtype=dtype,
        use_safetensors=True,
        variant="fp16" if device == "cuda" else None
    )

    pipe.to(device)

    # Load LoRA weights if file exists
    if os.path.exists(LORA_PATH):
        print(f"✅ Found LoRA checkpoint at {LORA_PATH}")
        pipe.load_lora_weights(LORA_PATH)
        pipe.fuse_lora()
        print("✅ LoRA weights loaded and fused")
    else:
        print(f"⚠️  LoRA checkpoint not found at {LORA_PATH}")
        print("⚠️  Continuing with base model only")

    # Try enable xformers (optional)
    if device == "cuda":
        try:
            pipe.enable_xformers_memory_efficient_attention()
            print("✅ xformers memory efficient attention enabled")
        except Exception as e:
            print("⚠️ xformers not available, continue without it")
            print(f"   Error: {e}")

    print("✅ Model loading complete!")
    return pipe
