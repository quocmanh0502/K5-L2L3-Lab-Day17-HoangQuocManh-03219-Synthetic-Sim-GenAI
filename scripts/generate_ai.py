"""Sinh ảnh ứng viên cho 5 nhóm kịch bản bằng SSD-1B (chạy được trên GPU 4 GB). Ảnh ra out/cand/."""
import json
import sys
from pathlib import Path

import torch
from diffusers import AutoencoderKL, EulerAncestralDiscreteScheduler, StableDiffusionXLPipeline

MODEL, REV = "segmind/SSD-1B", "60987f37e94cd59c36b1cba832b9f97b57395a10"
VAE = "madebyollin/sdxl-vae-fp16-fix"
SIZE, STEPS, CFG = (1152, 640), 28, 7.0
NEGATIVE = ("deformed, distorted limbs, extra limbs, fused people, warped wheels, duplicate, steering wheel, "
            "car interior, dashboard, text, watermark, timestamp, illustration, painting, 3d render, cartoon, close-up portrait")
PROMPTS = {
    "g1": ["dashcam photo, Vietnamese residential street, one small child stepping out from behind a parked city bus, wide road view, overcast day, realistic",
           "dashcam photo, schoolboy with backpack walking onto the road in front of a parked bus, Vietnamese street, shop houses, realistic, sharp",
           "realistic wide photo from a car windshield, Ho Chi Minh City street, large green bus parked at the right curb, a young girl running out from behind the bus"],
    "g2": ["dashcam photo, Hanoi street at night, heavy rain, pedestrian crossing, wet road reflections",
           "dashcam photo at night, pouring rain, a woman with an umbrella crossing the road ahead, cars with headlights, Hanoi shop signs, wet asphalt",
           "dashcam photo, rainy night in Vietnam, two people in raincoats crossing the street in front of a bus, reflections, realistic"],
    "g3": ["dashcam photo, narrow Vietnamese alley, parked cars, people walking, daytime",
           "dashcam photo, narrow street in Hanoi old quarter, daylight, cars parked on both sides, several pedestrians walking, realistic",
           "wide photo, Saigon narrow alley in the morning, a parked white car and a small van, a few people walking along the wall, documentary"],
    "g4": ["dashcam photo, Vietnamese road in dense fog, bus and cars ahead, person on roadside",
           "dashcam photo, foggy morning on a Vietnamese highway, one bus and one car ahead with red tail lights, a man walking on the shoulder",
           "dashcam photo, strong low sun glare straight ahead, backlit Vietnamese street, silhouettes of pedestrians, cars and a bus"],
    "g5": ["dashcam photo, crowded Vietnamese city street at rush hour, buses, cars, pedestrians",
           "dashcam photo, evening rush hour traffic jam in Hanoi, rows of cars and one bus, people crossing between the cars, realistic",
           "dashcam photo, rush hour in Ho Chi Minh City, a bus, cars and motorbikes, pedestrians on a crosswalk ahead, dusk",
           "dashcam photo, eye level, following a big city bus in slow evening traffic in Hanoi, cars in both lanes, a few pedestrians crossing close ahead, realistic",
           "dashcam photo from a car, stopped in traffic behind two cars next to a large red city bus, people walking across the street, Ho Chi Minh City, golden hour"],
}
PER_PROMPT = int(sys.argv[1]) if len(sys.argv) > 1 else 4
ONLY = sys.argv[2] if len(sys.argv) > 2 else ""  # ví dụ "g5_p4" để chỉ chạy một prompt
ROOT = Path(__file__).resolve().parents[1]
LOCAL = ROOT / "out/models"  # nếu đã tải sẵn thì dùng bản local, không thì lấy từ Hugging Face
model = LOCAL / "SSD-1B" if (LOCAL / "SSD-1B").exists() else MODEL
vae = LOCAL / "sdxl-vae-fp16-fix" if (LOCAL / "sdxl-vae-fp16-fix").exists() else VAE
out = ROOT / "out/cand"
out.mkdir(parents=True, exist_ok=True)
pipe = StableDiffusionXLPipeline.from_pretrained(
    str(model), revision=REV, vae=AutoencoderKL.from_pretrained(str(vae), torch_dtype=torch.float16),
    torch_dtype=torch.float16, variant="fp16", use_safetensors=True)
pipe.scheduler = EulerAncestralDiscreteScheduler.from_config(pipe.scheduler.config)
pipe.enable_model_cpu_offload()
pipe.enable_vae_tiling()
for k in range(PER_PROMPT):
    for group, prompts in PROMPTS.items():
        for p, prompt in enumerate(prompts):
            name = f"{group}_p{p + 1}_s{k}"
            if not name.startswith(ONLY):
                continue
            if (out / f"{name}.png").exists():
                continue
            seed = 20261201 + 1000 * int(group[1]) + 100 * p + k
            image = pipe(prompt, negative_prompt=NEGATIVE, width=SIZE[0], height=SIZE[1], num_inference_steps=STEPS,
                         guidance_scale=CFG, generator=torch.Generator("cpu").manual_seed(seed)).images[0]
            image.save(out / f"{name}.png")
            with open(out / "log.jsonl", "a", encoding="utf-8") as f:
                f.write(json.dumps({"candidate": name, "prompt": prompt, "seed": seed}) + "\n")
