#!/usr/bin/env python3
"""Example 3: Fetch image by ID."""

import os
from imagefx import ImageFX

# Get cookie from environment variable
google_cookie = os.environ.get("GOOGLE_COOKIE")
if not google_cookie:
    print("Cookie is missing :(")
    exit(1)

fx = ImageFX(google_cookie)

# Example media ID (replace with an actual media ID)
media_id = "your_media_id_here"  # Replace with actual media ID

try:
    fetched_image = fx.get_image_from_id(media_id)
    saved_path = fetched_image.save("./fetched_images/")
    print(f"[+] Image saved at: {saved_path}")
except Exception as e:
    print(f"[!] Error: {e}")
    print("Make sure you have a valid media ID and cookie")