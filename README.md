# ImageFX Python API

A Python client library for Google's ImageFX service. This library allows you to generate images from text prompts, fetch existing generated images, and create captions from images using Google's AI models.

🙏 **Special Thanks** to [Rohit Sharma](https://github.com/rohitaryal) for creating the original TypeScript package. This Python version is a faithful rewrite inspired by their excellent work.

## Features

- Generate images from text prompts
- Fetch images by their unique media ID
- Generate detailed captions from images
- Save generated images to local filesystem
- Command-line interface for easy usage

## Installation

```bash
pip install imagefx-python
```

## Usage

### Basic Image Generation

```python
from imagefx import ImageFX

# Initialize with your Google cookie
fx = ImageFX(cookie="your_google_cookie_here")

# Generate images from a prompt
images = fx.generate_image("A beautiful landscape with mountains")

# Save the generated images
for i, image in enumerate(images):
    saved_path = image.save("./output")
    print(f"Image saved at: {saved_path}")
```

### Command Line Usage

```bash
# Generate images
python -m imagefx generate --prompt "A cute cat" --cookie "your_cookie" --dir ./output

# Generate captions from an image
python -m imagefx caption --image path/to/image.jpg --type jpg --cookie "your_cookie"

# Fetch an image by its media ID
python -m imagefx fetch <media_id> --cookie "your_cookie" --dir ./output
```

## Requirements

- Python 3.7+
- requests library
- yarl library (for URL handling)

## License

MIT