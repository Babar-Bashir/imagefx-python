#!/usr/bin/env python3
"""Example 2: Detailed prompt usage."""

import os
from imagefx import ImageFX, Prompt, ASPECT_RATIOS, MODELS

# Get cookie from environment variable
google_cookie = os.environ.get("GOOGLE_COOKIE")
if not google_cookie:
    print("Cookie is missing :(")
    exit(1)

fx = ImageFX(google_cookie)

# Create a detailed prompt
detailed_prompt = Prompt(
    prompt="A beautiful landscape with mountains and a lake at sunset",
    seed=42,
    number_of_images=2,
    aspect_ratio=ASPECT_RATIOS["LANDSCAPE"],
    generation_model=MODELS["IMAGEN_3_5"]
)

generated_images = fx.generate_image(detailed_prompt)

for i, image in enumerate(generated_images):
    saved_path = image.save(f"./output/prompt_example_{i}")
    print(f"[+] Image {i+1} saved at: {saved_path}")