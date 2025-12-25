# ImageFX Python API - Project Structure

This project is a complete Python rewrite of the original TypeScript ImageFX API client. It provides the same functionality as the original library but using Python.

## Project Structure

```
imagefx_python/
├── README.md                 # Project documentation
├── setup.py                  # Setup configuration for pip
├── pyproject.toml           # Modern Python project configuration
├── requirements.txt         # Python dependencies
├── imagefx/                 # Main package directory
│   ├── __init__.py          # Package initialization
│   ├── __main__.py          # Entry point for module execution
│   ├── core.py              # Main ImageFX class
│   ├── account.py           # Account management
│   ├── prompt.py            # Prompt representation
│   ├── image.py             # Image representation
│   ├── constants.py         # Constants and enums
│   ├── errors.py            # Custom exception classes
│   └── cli.py               # Command-line interface
├── examples/                # Usage examples
│   ├── generate_and_save.py
│   ├── detailed_prompt.py
│   ├── fetch_by_id.py
│   └── comprehensive_demo.py
└── tests/                   # Test files
    └── test_basic.py
```

## Key Features Implemented

1. **ImageFX Class**: Main entry point with methods for generating images, fetching by ID, and creating captions
2. **Account Management**: Handles session management and authentication tokens
3. **Prompt System**: Creates structured prompts with configurable parameters
4. **Image Handling**: Represents generated images and provides save functionality
5. **CLI Interface**: Command-line tools for all major operations
6. **Error Handling**: Comprehensive error classes for different failure scenarios
7. **Constants**: Enums for models, aspect ratios, and image types

## Dependencies

- `requests`: For HTTP requests to the Google ImageFX API
- Standard library modules: `json`, `base64`, `os`, `argparse`, `pathlib`, etc.

## Usage Examples

### Library Usage:
```python
from imagefx import ImageFX, Prompt

fx = ImageFX("your_google_cookie")
images = fx.generate_image("A beautiful landscape")
for img in images:
    path = img.save("./output")
    print(f"Saved: {path}")
```

### CLI Usage:
```bash
# Generate images
imagefx generate --prompt "A cute cat" --cookie "your_cookie" --dir ./output

# Generate captions
imagefx caption --image path/to/image.jpg --type jpg --cookie "your_cookie"

# Fetch by ID
imagefx fetch <media_id> --cookie "your_cookie" --dir ./output
```

## Differences from TypeScript Version

1. **Language**: Python instead of TypeScript
2. **HTTP Library**: `requests` instead of `fetch`
3. **File I/O**: Python's built-in file operations
4. **CLI**: `argparse` instead of `yargs`
5. **Structure**: Similar OOP structure but Python idioms

## Testing

Run tests with:
```bash
python -m pytest tests/
```

## Installation

```bash
pip install -e .  # For development
# or
pip install imagefx-python  # For release
```

The Python version maintains all the functionality of the original TypeScript library while using Python's ecosystem and idioms.