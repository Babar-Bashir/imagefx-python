"""Prompt representation for the ImageFX library."""

import json
from typing import Dict, Any, Optional
from .constants import ASPECT_RATIOS, MODELS
from .errors import PromptError


class Prompt:
    """Represents a prompt that describes visual property of image to be generated."""
    
    def __init__(self, 
                 prompt: str,
                 seed: int = 0,
                 number_of_images: int = 1,
                 aspect_ratio: str = ASPECT_RATIOS["LANDSCAPE"],
                 generation_model: str = MODELS["IMAGEN_3_5"]):
        self.seed = seed
        self.prompt = prompt
        self.number_of_images = number_of_images
        self.aspect_ratio = aspect_ratio
        self.generation_model = generation_model
        
        # Validate inputs
        if not self.prompt or not self.prompt.strip():
            raise PromptError("Prompt cannot be empty")
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert the prompt to a dictionary for API requests."""
        return {
            "userInput": {
                "candidatesCount": self.number_of_images,
                "prompts": [self.prompt],
                "seed": self.seed
            },
            "clientContext": {
                "sessionId": ";1757113025397",
                "tool": "IMAGE_FX"
            },
            "modelInput": {
                "modelNameType": self.generation_model
            },
            "aspectRatio": self.aspect_ratio
        }
    
    def to_json(self) -> str:
        """Convert the prompt to JSON string."""
        return json.dumps(self.to_dict())
    
    def __str__(self) -> str:
        """String representation of the prompt."""
        return self.to_json()