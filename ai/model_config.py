"""
Configuration module for AI models.
Defines model parameters, safety settings, and standard configurations.
"""

from typing import Any, Dict
from app.config import Config

# Default settings for generation
DEFAULT_TEMPERATURE = 0.7
DEFAULT_TOP_P = 0.95
DEFAULT_MAX_OUTPUT_TOKENS = 8192

def get_default_generation_config() -> Dict[str, Any]:
    """
    Returns the default configuration parameters for Gemini model generation.
    
    Returns:
        Dict[str, Any]: Dictionary of configuration options.
    """
    return {
        "temperature": DEFAULT_TEMPERATURE,
        "top_p": DEFAULT_TOP_P,
        "max_output_tokens": DEFAULT_MAX_OUTPUT_TOKENS,
    }

def get_model_name() -> str:
    """
    Returns the configured Gemini model name.
    
    Returns:
        str: Model identifier string.
    """
    return Config.get_model_name()
