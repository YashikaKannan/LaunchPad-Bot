"""
Gemini Client Wrapper for LaunchPad Bot.
Acts as the single point of contact for all AI agents requesting LLM responses.
"""

import threading
from typing import Any, Dict, Optional
from google import genai
from google.genai import types
from app.config import Config, ConfigError
from ai.model_config import get_model_name, get_default_generation_config
from utils.logger import logger

_client_lock = threading.Lock()
_client_instance: Optional[genai.Client] = None

def get_client() -> genai.Client:
    """
    Returns a thread-safe, cached singleton instance of the google-genai Client.
    
    Returns:
        genai.Client: The Google GenAI client instance.
        
    Raises:
        ConfigError: If the Google API key validation fails.
        Exception: If Google GenAI Client initialization fails.
    """
    global _client_instance
    if _client_instance is not None:
        return _client_instance
        
    with _client_lock:
        if _client_instance is None:
            try:
                api_key = Config.get_api_key()
                logger.info("Initializing Google GenAI Client in ai/gemini_client.py...")
                _client_instance = genai.Client(api_key=api_key)
                logger.info("Google GenAI Client initialized successfully.")
            except ConfigError as ce:
                logger.error(f"Configuration error during Gemini client initialization: {ce}")
                raise ce
            except Exception as e:
                logger.error(f"Unexpected error initializing Gemini Client: {e}")
                raise e
                
    return _client_instance

def generate_response(
    prompt: str,
    system_instruction: Optional[str] = None,
    generation_config: Optional[Dict[str, Any]] = None,
    json_mode: bool = False
) -> str:
    """
    Core function for agents to generate responses from Gemini.
    
    Args:
        prompt (str): The prompt message.
        system_instruction (Optional[str]): The system prompt detailing persona/guidelines.
        generation_config (Optional[Dict[str, Any]]): Execution parameter overrides.
        json_mode (bool): If True, requests JSON output format from Gemini.
        
    Returns:
        str: Generated content string.
        
    Raises:
        Exception: If the Gemini API call fails.
    """
    client = get_client()
    model_name = get_model_name()
    
    # Load default configs
    config_dict = get_default_generation_config()
    if generation_config:
        config_dict.update(generation_config)
        
    # Formulate configuration arguments
    config_args: Dict[str, Any] = {
        "temperature": config_dict.get("temperature"),
        "top_p": config_dict.get("top_p"),
        "max_output_tokens": config_dict.get("max_output_tokens"),
    }
    
    if system_instruction:
        config_args["system_instruction"] = system_instruction
        
    if json_mode:
        config_args["response_mime_type"] = "application/json"
        
    # Create GenAI sdk configurations
    gen_config = types.GenerateContentConfig(**config_args)
    
    try:
        logger.debug(f"Sending content generation request to {model_name} (JSON Mode: {json_mode})...")
        response = client.models.generate_content(
            model=model_name,
            contents=prompt,
            config=gen_config
        )
        logger.debug("Response received successfully.")
        return response.text or ""
    except Exception as e:
        logger.error(f"Failed to generate response from model {model_name}: {e}")
        raise e
