"""Constants for the ImageFX library."""

from typing import Dict, Any

# Model types
MODEL_IMAGEN_3_5 = "IMAGEN_3_5"

MODELS = {
    "IMAGEN_3_5": MODEL_IMAGEN_3_5
}

# Aspect ratios
ASPECT_RATIO_SQUARE = "IMAGE_ASPECT_RATIO_SQUARE"
ASPECT_RATIO_PORTRAIT = "IMAGE_ASPECT_RATIO_PORTRAIT"
ASPECT_RATIO_LANDSCAPE = "IMAGE_ASPECT_RATIO_LANDSCAPE"
ASPECT_RATIO_LANDSCAPE_FOUR_THREE = "IMAGE_ASPECT_RATIO_LANDSCAPE_FOUR_THREE"
ASPECT_RATIO_UNSPECIFIED = "IMAGE_ASPECT_RATIO_UNSPECIFIED"

ASPECT_RATIOS = {
    "SQUARE": ASPECT_RATIO_SQUARE,
    "PORTRAIT": ASPECT_RATIO_PORTRAIT,
    "LANDSCAPE": ASPECT_RATIO_LANDSCAPE,
    "MOBILE_LANDSCAPE": ASPECT_RATIO_LANDSCAPE_FOUR_THREE,
    "UNSPECIFIED": ASPECT_RATIO_UNSPECIFIED
}

# Image types
IMAGE_TYPES = {
    "JPEG": "jpeg",
    "JPG": "jpg",
    "JPE": "jpe",
    "PNG": "png",
    "GIF": "gif",
    "WEBP": "webp",
    "SVG": "svg",
    "BMP": "bmp",
    "TIFF": "tiff",
    "APNG": "apng",
    "AVIF": "avif"
}

# Default headers for API requests
DEFAULT_HEADERS = {
    "Origin": "https://labs.google",
    "content-type": "application/json",
    "Referer": "https://labs.google/fx/tools/image-fx"
}