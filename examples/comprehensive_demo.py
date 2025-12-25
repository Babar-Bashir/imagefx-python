#!/usr/bin/env python3
"""
Comprehensive example demonstrating all ImageFX functionality.

This example shows how to:
1. Generate images from text prompts
2. Fetch images by ID
3. Generate captions from images
"""

import os
from imagefx import ImageFX, Prompt, ASPECT_RATIOS, MODELS

def main():
    # Get cookie from environment variable
    google_cookie = os.environ.get("GOOGLE_COOKIE")
    if not google_cookie:
        print("Cookie is missing :(")
        print("Set the GOOGLE_COOKIE environment variable with your Google account cookie")
        return

    # Initialize the ImageFX client
    fx = ImageFX(google_cookie)

    print("=== ImageFX Python API Demo ===\n")

    # Example 1: Generate images with a simple prompt
    print("1. Generating images from a simple prompt...")
    try:
        simple_images = fx.generate_image("A beautiful sunset over mountains", retries=1)
        print(f"Generated {len(simple_images)} image(s)")
        for i, img in enumerate(simple_images[:2]):  # Save only first 2 to avoid too many files
            saved_path = img.save("./demo_output/simple")
            print(f"  Saved image {i+1} at: {saved_path}")
    except Exception as e:
        print(f"  Error generating simple images: {e}")

    # Example 2: Generate images with detailed prompt
    print("\n2. Generating images with a detailed prompt...")
    try:
        detailed_prompt = Prompt(
            prompt="A futuristic cityscape at night with flying cars and neon lights",
            seed=123,
            number_of_images=2,
            aspect_ratio=ASPECT_RATIOS["LANDSCAPE"],
            generation_model=MODELS["IMAGEN_3_5"]
        )
        
        detailed_images = fx.generate_image(detailed_prompt, retries=1)
        print(f"Generated {len(detailed_images)} image(s) with detailed prompt")
        for i, img in enumerate(detailed_images):
            saved_path = img.save("./demo_output/detailed")
            print(f"  Saved detailed image {i+1} at: {saved_path}")
    except Exception as e:
        print(f"  Error generating detailed images: {e}")

    # Example 3: Generate images with different aspect ratios
    print("\n3. Generating images with different aspect ratios...")
    try:
        square_prompt = Prompt(
            prompt="A majestic lion's face, detailed portrait",
            aspect_ratio=ASPECT_RATIOS["SQUARE"]
        )
        
        square_images = fx.generate_image(square_prompt, retries=1)
        print(f"Generated {len(square_images)} square image(s)")
        for i, img in enumerate(square_images):
            saved_path = img.save("./demo_output/square")
            print(f"  Saved square image {i+1} at: {saved_path}")
    except Exception as e:
        print(f"  Error generating square images: {e}")

    # Example 4: Generate captions from an image (if you have one)
    # Note: This would require an actual image file to work
    print("\n4. To generate captions from an image, use:")
    print("   fx.generate_captions_from_image('path/to/your/image.jpg', 'jpg', count=2)")
    
    # Example 5: Fetch an image by ID (if you have a media ID)
    # Note: This would require an actual media ID to work
    print("\n5. To fetch an image by ID, use:")
    print("   fetched_image = fx.get_image_from_id('your_media_id_here')")
    print("   saved_path = fetched_image.save('./fetched_images/')")

    print("\n=== Demo completed ===")
    print("Check the ./demo_output/ directory for generated images")
    print("Note: Some operations require valid cookies and may be rate-limited by Google's API")


if __name__ == "__main__":
    main()