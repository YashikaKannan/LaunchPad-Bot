"""
Generic helper functions for LaunchPad Bot.
Contains common utilities unrelated to AI or Gemini configurations.
"""

def clean_text(text: str) -> str:
    """
    Cleans raw text by stripping leading/trailing whitespace and normalized spaces.
    
    Args:
        text (str): Input text string.
        
    Returns:
        str: Cleaned text.
    """
    if not text:
        return ""
    return " ".join(text.strip().split())
