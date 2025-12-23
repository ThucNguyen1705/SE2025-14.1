# Vietnamese Oil Painting Generator

**Vietnamese Oil Painting Generator** is a text-to-image generation project based on Stable Diffusion, fine-tuned using **LoRA** to generate oil painting–style images inspired by Vietnamese landscapes and cultural scenes.

The project combines real-world Vietnamese visual content with artistic oil painting characteristics, enabling the model to produce stylistically consistent artwork from textual prompts.

---

## Project Overview

- Task: Text-to-Image Generation  
- Domain: Artistic Image Synthesis  
- Style Focus: Oil Painting  
- Cultural Theme: Vietnamese landscapes and culture  
- Fine-tuning Method: LoRA (Low-Rank Adaptation)

---

## Model

- Base Model: Stable Diffusion (to be specified)  
- Architecture: Latent Diffusion Model  
- Fine-tuning Scope: Cross-attention layers via LoRA  
- Output: Oil painting–style images  

---

## Dataset

The dataset is constructed to balance semantic content learning and artistic style learning.

- Total images: ~1,300  
  - ~1,200 real-world images of Vietnamese locations and environments  
  - ~100 oil painting artworks  
- Training objective:
  - Learn Vietnamese visual characteristics (landscape, architecture, atmosphere)
  - Learn oil painting texture, color palette, and brush strokes

> Note: The dataset is currently private and used for internal training only.

---

## Data Processing

- Image resizing to a fixed resolution  
- Aspect-ratio–preserving cropping  
- Image quality filtering  
- Normalization compatible with Stable Diffusion  
- Caption-based supervision  

---

## Captioning Strategy

- Each image is paired with a text caption  
- Captions describe:
  - Scene content (location, environment, objects)
  - Artistic attributes (oil painting style, brush strokes, lighting)
- Caption format follows Stable Diffusion prompt conventions  

---

## Training Configuration

| Parameter | Value |
|---------|------|
| Resolution | TBD |
| Batch size | TBD |
| Learning rate | TBD |
| Optimizer | TBD |
| Training steps / epochs | TBD |
| Mixed precision | FP16 |
| LoRA rank | TBD |

---

## Training Procedure

Example training command (placeholder):

```bash
accelerate launch train_lora.py \
  --pretrained_model_name_or_path BASE_MODEL \
  --train_data_dir DATASET_PATH \
  --resolution XXX \
  --train_batch_size XX \
  --learning_rate X.XXe-X \
  --max_train_steps XXXX \
  --output_dir output
```

---

## Inference

The trained LoRA weights can be loaded using Diffusers or Stable Diffusion WebUI.

Example prompt:

```
An oil painting of a Vietnamese countryside landscape,
traditional houses, rice fields, warm lighting,
oil painting style, detailed brush strokes
```

---

## Results

Qualitative and quantitative evaluation results will be added after full experimentation.

Preliminary observations:
- Consistent oil painting textures  
- Clear Vietnamese environmental characteristics  
- Stable composition across different prompts  

---

## Limitations

- Limited number of oil painting reference images  
- Potential overfitting on common landscape patterns  
- Not optimized for portrait generation  

---

## Future Work

- Expand oil painting dataset  
- Experiment with SDXL-based fine-tuning  
- Region-specific style adaptation  
- Public demo deployment (e.g., HuggingFace Spaces)

---

## License

License information will be specified in a future update.

---

## Team

Vietnamese Oil Painting Generator Team  
