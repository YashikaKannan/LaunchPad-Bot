"""
Base Agent class for LaunchPad Bot.
All specialist agents inherit from this class to standardize initialization,
prompt loading, logging, and response generation.
"""

from typing import Optional
from ai.gemini_client import generate_response
from utils.logger import logger

class BaseAgent:
    """Base class for all specialist agents."""
    
    def __init__(self, name: str, system_prompt: str) -> None:
        """
        Initializes the agent.
        
        Args:
            name (str): The name of the agent (e.g. "Career Agent").
            system_prompt (str): The system prompt/instructions for the agent.
        """
        self.name: str = name
        self.system_prompt: str = system_prompt
        logger.info(f"Agent '{self.name}' initialized.")

    def run(self, prompt: str, context: Optional[str] = None) -> str:
        """
        Executes the agent's LLM generation.
        
        Args:
            prompt (str): The user query or target command.
            context (Optional[str]): Additional text data (like parsed PDFs or memory data)
                                     to append to the prompt.
                                     
        Returns:
            str: Agent response formatted according to its system instructions.
        """
        logger.info(f"Running {self.name}...")
        
        # Build prompt with context if available
        full_prompt = prompt
        if context:
            full_prompt = f"Context:\n{context}\n\nUser Request: {prompt}"
            
        try:
            response = generate_response(
                prompt=full_prompt,
                system_instruction=self.system_prompt
            )
            logger.info(f"Agent {self.name} completed successfully.")
            return response
        except Exception as e:
            error_msg = f"Agent {self.name} encountered an error: {e}"
            logger.error(error_msg)
            # Standardized fallback response structure
            return (
                f"Agent: {self.name}\n"
                f"Task: Processing user query\n"
                f"Findings: Error occurred during execution.\n"
                f"Recommendations: Please try again or check the system logs. (Error: {e})\n"
                f"Confidence: Low\n"
            )
