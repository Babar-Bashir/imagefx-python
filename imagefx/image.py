"""Image representation for the ImageFX library."""

import os
import base64
from typing import Dict, Any, Optional
from pathlib import Path
from .constants import ASPECT_RATIOS, MODELS
from .errors import ImageError


class Image:
    """Represents a generated image."""
    
    def __init__(self, data: Dict[str, Any]):
        if not data.get('encodedImage') or not data['encodedImage'].strip():
            raise ImageError("Encoded image data is required")
        
        self.seed = data['seed']
        self.model = data['modelNameType']
        self.prompt = data['prompt']
        self.aspect_ratio = data['aspectRatio']
        self.encoded_image = data['encodedImage']
        self.media_id = data['mediaGenerationId']
        self.workflow_id = data.get('workflowId', '')
        self.fingerprint_id = data.get('fingerprintLogRecordId', '')
    
    def save(self, file_path: str = ".") -> str:
        """Saves image to specified path with timestamp as name.
        
        Args:
            file_path: Directory for the image to be saved
            
        Returns:
            Path where the image was saved
        """
        # Create a unique image name to prevent collisions
        import uuid
        image_name = f"image-{str(uuid.uuid4())[:8]}.png"
        
        save_dir = Path(file_path)
        if not save_dir.exists():
            print(f"[*] Creating destination dir: {file_path}")
            save_dir.mkdir(parents=True, exist_ok=True)
        
        full_path = save_dir / image_name
        
        try:
            # Decode the base64 image data and write to file
            with open(full_path, 'wb') as f:
                f.write(base64.b64decode(self.encoded_image))
            
            return str(full_path)
        except Exception as e:
            raise ImageError(f"Failed to save image: {str(e)}")