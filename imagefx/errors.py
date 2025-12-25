"""Custom exception classes for the ImageFX library."""


class ImageFXError(Exception):
    """Base exception for ImageFX operations."""
    
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message


class AccountError(ImageFXError):
    """Exception raised for account-related errors."""
    
    def __init__(self, message: str, code: str = None):
        super().__init__(message)
        self.code = code


class PromptError(ImageFXError):
    """Exception raised for prompt-related errors."""
    
    def __init__(self, message: str):
        super().__init__(message)


class ImageError(ImageFXError):
    """Exception raised for image-related errors."""
    
    def __init__(self, message: str):
        super().__init__(message)