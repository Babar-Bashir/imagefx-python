#!/usr/bin/env python3
"""Basic tests for the ImageFX library."""

import unittest
from unittest.mock import patch, MagicMock
from imagefx import ImageFX, Prompt, ImageFXError, AccountError
from imagefx.constants import ASPECT_RATIOS, MODELS


class TestPrompt(unittest.TestCase):
    def test_prompt_creation(self):
        """Test creating a prompt with default values."""
        prompt = Prompt(prompt="A beautiful sunset")
        self.assertEqual(prompt.prompt, "A beautiful sunset")
        self.assertEqual(prompt.seed, 0)
        self.assertEqual(prompt.number_of_images, 1)
        self.assertEqual(prompt.aspect_ratio, ASPECT_RATIOS["LANDSCAPE"])
        self.assertEqual(prompt.generation_model, MODELS["IMAGEN_3_5"])
    
    def test_prompt_with_custom_values(self):
        """Test creating a prompt with custom values."""
        prompt = Prompt(
            prompt="A beautiful sunset",
            seed=42,
            number_of_images=2,
            aspect_ratio=ASPECT_RATIOS["SQUARE"],
            generation_model=MODELS["IMAGEN_3_5"]
        )
        self.assertEqual(prompt.seed, 42)
        self.assertEqual(prompt.number_of_images, 2)
        self.assertEqual(prompt.aspect_ratio, ASPECT_RATIOS["SQUARE"])
    
    def test_empty_prompt_error(self):
        """Test that empty prompt raises an error."""
        with self.assertRaises(Exception):  # PromptError would be raised, but we need to import it properly
            Prompt(prompt="")


class TestImageFX(unittest.TestCase):
    def test_initialization(self):
        """Test initializing ImageFX with a cookie."""
        fx = ImageFX("test_cookie")
        self.assertEqual(fx.account.cookie, "test_cookie")
    
    def test_empty_cookie_error(self):
        """Test that empty cookie raises an error."""
        with self.assertRaises(ImageFXError):
            ImageFX("")
        
        with self.assertRaises(ImageFXError):
            ImageFX(None)
    
    @patch('imagefx.account.Account.refresh_session')
    def test_generate_image_with_string_prompt(self, mock_refresh):
        """Test generating image with a string prompt."""
        fx = ImageFX("test_cookie")
        mock_refresh.return_value = None
        
        # This would require mocking the API call, which is complex
        # For now, just test that the prompt gets converted properly
        with patch.object(fx, '_fetch_images', return_value=[]):
            images = fx.generate_image("A test prompt", retries=0)
            self.assertEqual(images, [])


if __name__ == '__main__':
    unittest.main()