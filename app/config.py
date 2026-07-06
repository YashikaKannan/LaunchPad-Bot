"""
Configuration module for LaunchPad Bot.
Handles loading environment variables, validating credentials, and managing settings.
"""

import os
from typing import Dict, Any
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class ConfigError(Exception):
    """Exception raised for errors in the configuration."""
    pass

class Config:
    """Class to manage application configurations."""
    
    @staticmethod
    def get_api_key() -> str:
        """
        Retrieves and validates the Google API Key.
        
        Returns:
            str: The Google API Key.
            
        Raises:
            ConfigError: If the GOOGLE_API_KEY environment variable is not set.
        """
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ConfigError(
                "GOOGLE_API_KEY environment variable is missing. "
                "Please set it in your .env file."
            )
        return api_key

    @staticmethod
    def get_model_name() -> str:
        """
        Retrieves the Gemini model name.
        
        Returns:
            str: The model name, default is "gemini-2.5-flash".
        """
        return os.getenv("MODEL_NAME", "gemini-2.5-flash")

    @staticmethod
    def is_debug() -> bool:
        """
        Determines if the application is running in debug mode.
        
        Returns:
            bool: True if DEBUG is set to 'true' (case-insensitive), False otherwise.
        """
        debug_val = os.getenv("DEBUG", "False").lower()
        return debug_val in ("true", "1", "t", "yes")

    @staticmethod
    def get_gemini_config() -> Dict[str, Any]:
        """
        Provides model configuration settings for Gemini generation.
        
        Returns:
            Dict[str, Any]: Configuration dictionary for Gemini generation.
        """
        return {
            "temperature": 0.7,
            "top_p": 0.95,
            "max_output_tokens": 8192,
        }
