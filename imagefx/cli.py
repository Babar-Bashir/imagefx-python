#!/usr/bin/env python3
"""Command-line interface for ImageFX."""

import argparse
import sys
from typing import List
from . import ImageFX, Prompt, ASPECT_RATIOS, MODELS, IMAGE_TYPES


def generate_command(args):
    """Handle the generate command."""
    if not args.cookie:
        print("Cookie value is missing :(")
        return
    
    if not args.prompt:
        args.prompt = "A prompt engineer who forgets to give prompt to AI"
    
    fx = ImageFX(args.cookie)
    prompt = Prompt(
        prompt=args.prompt,
        seed=args.seed,
        number_of_images=args.count,
        aspect_ratio=ASPECT_RATIOS.get(args.size, ASPECT_RATIOS["LANDSCAPE"]),
        generation_model=MODELS.get(args.model, MODELS["IMAGEN_3_5"])
    )
    
    print("[*] Generating. Please wait...")
    
    try:
        generated_images = fx.generate_image(prompt, args.retry)
        for image in generated_images:
            try:
                saved_path = image.save(args.dir)
                print(f"[+] Image saved at: {saved_path}")
            except Exception as e:
                print(f"[!] Failed to save an image: {e}")
    except Exception as e:
        print(f"[!] Error generating images: {e}")


def caption_command(args):
    """Handle the caption command."""
    if not args.cookie:
        print("Cookie value is missing :(")
        return
    
    if not args.image:
        print("Image is not provided")
        return
    
    if args.type not in IMAGE_TYPES.values():
        print(f"Invalid image type provided, valid types are: \n{', '.join(IMAGE_TYPES.keys())}")
        return
    
    fx = ImageFX(args.cookie)
    
    print("[*] Generating captions ...")
    
    try:
        generated_captions = fx.generate_captions_from_image(
            args.image,
            IMAGE_TYPES.get(args.type.upper(), "png"),
            args.count
        )
        
        for i, caption in enumerate(generated_captions, 1):
            print(f"[{i}] {caption}")
    except Exception as e:
        print(f"[!] Error generating captions: {e}")


def fetch_command(args):
    """Handle the fetch command."""
    fx = ImageFX(args.cookie)
    
    try:
        fetched_image = fx.get_image_from_id(args.media_id)
        
        try:
            saved_path = fetched_image.save(args.dir)
            print(f"[+] Image saved at: {saved_path}")
        except Exception as e:
            print(f"[!] Failed to save an image: {e}")
    except Exception as e:
        print(f"[!] Error fetching image: {e}")


def main():
    parser = argparse.ArgumentParser(description="ImageFX CLI")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Generate command
    generate_parser = subparsers.add_parser('generate', help='Generate new images')
    generate_parser.add_argument('--prompt', '-p', type=str, help='Textual description of image to be generated')
    generate_parser.add_argument('--model', '-m', type=str, default='IMAGEN_3_5', 
                                choices=MODELS.keys(), help='Model to be used for image generation')
    generate_parser.add_argument('--count', '-n', type=int, default=4, 
                                help='Number of images to generate [Max: 8]')
    generate_parser.add_argument('--size', '-sz', type=str, default='LANDSCAPE',
                                choices=list(ASPECT_RATIOS.keys()), 
                                help='Aspect ratio of image to be generated')
    generate_parser.add_argument('--seed', '-s', type=int, default=0, 
                                help='Seed value for image to be generated')
    generate_parser.add_argument('--retry', '-r', type=int, default=1, 
                                help='Number of retries if in case fetch fails')
    generate_parser.add_argument('--dir', '-d', type=str, default='.', 
                                help='Directory to save generated images')
    generate_parser.add_argument('--cookie', '-c', type=str, required=True, 
                                help='Google account cookie')
    
    # Caption command
    caption_parser = subparsers.add_parser('caption', help='Generate detailed caption(s) from image')
    caption_parser.add_argument('--image', '-i', type=str, required=True, 
                               help='Path to the image to be captioned')
    caption_parser.add_argument('--type', '-t', type=str, required=True, 
                               help='Type of image (eg: png, jpeg, webp, etc)')
    caption_parser.add_argument('--count', '-n', type=int, default=1, 
                               help='Number of captions to generate')
    caption_parser.add_argument('--cookie', '-c', type=str, required=True, 
                               help='Google account cookie')
    
    # Fetch command
    fetch_parser = subparsers.add_parser('fetch', help='Download a generated image with its mediaId')
    fetch_parser.add_argument('media_id', type=str, help='Unique ID of generated image')
    fetch_parser.add_argument('--dir', '-d', type=str, default='.', 
                             help='Directory to save generated images')
    fetch_parser.add_argument('--cookie', '-c', type=str, required=True, 
                             help='Google account cookie')
    
    args = parser.parse_args()
    
    if args.command == 'generate':
        generate_command(args)
    elif args.command == 'caption':
        caption_command(args)
    elif args.command == 'fetch':
        fetch_command(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()