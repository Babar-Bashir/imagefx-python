"""Main ImageFX class for interacting with Google's ImageFX API."""

import json
import base64
import os
from typing import List, Dict, Any, Union
from .account import Account
from .prompt import Prompt
from .image import Image
from .constants import DEFAULT_HEADERS, IMAGE_TYPES
from .errors import ImageFXError, AccountError
import requests


class ImageFX:
    """Main class for interacting with Google's ImageFX service."""
    
    def __init__(self, cookie: str):
        """Initialize ImageFX with a Google account cookie.
        
        Args:
            cookie: Google account cookie for authentication
        """
        if not cookie or not cookie.strip():
            raise ImageFXError("Cookie is required and cannot be empty")
        
        self.account = Account(cookie)
    
    def generate_image(self, prompt: Union[str, Prompt], retries: int = 0) -> List[Image]:
        """Generates image from a given prompt.
        
        Args:
            prompt: Description of image or a Prompt object
            retries: Number of retries if the request fails
            
        Returns:
            List containing generated image(s)
        """
        if isinstance(prompt, str):
            if not prompt.strip():
                raise ImageFXError("Prompt cannot be empty")
            prompt_obj = Prompt(prompt=prompt)
        elif isinstance(prompt, Prompt):
            prompt_obj = prompt
        else:
            raise ImageFXError("Provided prompt is not a string or instance of Prompt")
        
        self.account.refresh_session()
        
        generated_images_data = self._fetch_images(prompt_obj, retries)
        return [Image(data) for data in generated_images_data]
    
    def get_image_from_id(self, image_id: str) -> Image:
        """Gets generated image from its unique media ID.
        
        Args:
            image_id: Unique media id for a generated image
            
        Returns:
            Image identified by its ID
        """
        if not image_id or not image_id.strip():
            raise ImageFXError("Image ID is required and cannot be empty")
        
        self.account.refresh_session()
        
        url = "https://labs.google/fx/api/trpc/media.fetchMedia"
        params = {
            "input": json.dumps({"json": {"mediaKey": image_id}})
        }
        
        response = requests.get(url, params=params, headers=self.account.get_auth_headers())
        
        if not response.ok:
            raise ImageFXError(f"Server responded with unexpected response ({response.status_code}): {response.text}")
        
        parsed_response = response.json()
        requested_image = parsed_response.get('result', {}).get('data', {}).get('json', {}).get('result', {}).get('image')
        
        if not requested_image:
            raise ImageFXError("Server responded with empty image")
        
        # Remove unnecessary fields
        requested_image.pop('mediaVisibility', None)
        requested_image.pop('previousMediaGenerationId', None)
        
        return Image(requested_image)
    
    def generate_captions_from_image(self, image_path: str, image_type: str, count: int = 1) -> List[str]:
        """Generate a detailed caption from an image.
        
        Args:
            image_path: Path to the image to be used
            image_type: Type of image (png, jpeg, etc.)
            count: Number of captions to generate
            
        Returns:
            Array with `count` number of captions
        """
        if not os.path.exists(image_path):
            raise ImageFXError(f"Image doesn't exist at path: {image_path}")
        
        # Read and encode the image
        try:
            with open(image_path, 'rb') as f:
                image_data = f.read()
                base64_encoded_image = base64.b64encode(image_data).decode('utf-8')
                base64_encoded_image = f"data:image/{image_type};base64,{base64_encoded_image}"
        except Exception as e:
            raise ImageFXError(f"Failed to read image: {str(e)}")
        
        self.account.refresh_session()
        
        url = "https://labs.google/fx/api/trpc/backbone.captionImage"
        body = {
            "json": {
                "clientContext": {"sessionId": ";1758297717089", "workflowId": ""},
                "captionInput": {
                    "candidatesCount": count,
                    "mediaInput": {
                        "mediaCategory": "MEDIA_CATEGORY_SUBJECT",
                        "rawBytes": base64_encoded_image,
                    }
                }
            }
        }
        
        response = requests.post(
            url,
            json=body,
            headers=self.account.get_auth_headers()
        )
        
        if not response.ok:
            raise ImageFXError(f"Server responded with unexpected response ({response.status_code}): {response.text}")
        
        parsed_response = response.json()
        image_captions = parsed_response.get('result', {}).get('data', {}).get('json', {}).get('result', {}).get('candidates')
        
        if not image_captions or len(image_captions) == 0:
            raise ImageFXError(f"Image caption was not in the response: {response.text}")
        
        return [caption['output'] for caption in image_captions]
    
    def _fetch_images(self, prompt: Prompt, retries: int = 0) -> List[Dict[str, Any]]:
        """Fetches generated images from Google ImageFX API.
        
        Args:
            prompt: The prompt to generate images from
            retries: Number of retries if the request fails
            
        Returns:
            List of dictionaries containing image data
        """
        try:
            headers = self.account.get_auth_headers()
            headers.update(DEFAULT_HEADERS)
            
            response = requests.post(
                "https://aisandbox-pa.googleapis.com/v1:runImageFx",
                data=str(prompt),
                headers=headers
            )
            
            if not response.ok:
                if retries > 0:
                    print("[!] Failed to generate image. Retrying...")
                    return self._fetch_images(prompt, retries - 1)
                
                raise ImageFXError(f"Server responded with invalid response ({response.status_code}): {response.text}")
            
            json_response = response.json()
            generated_images = json_response.get('imagePanels', [{}])[0].get('generatedImages')
            
            if not generated_images:
                raise ImageFXError("Server responded with empty images")
            
            return generated_images
        
        except requests.RequestException as e:
            if retries > 0:
                print("[!] Failed to generate image. Retrying...")
                return self._fetch_images(prompt, retries - 1)
            
            raise ImageFXError(f"Failed to generate image: {str(e)}")