"""
Career Agent for LaunchPad Bot.
Assists users with resume feedback, interviews, and skill-gap identification.
"""

from typing import Optional
from agents.base_agent import BaseAgent
from ai.prompts import CAREER_AGENT_SYSTEM_PROMPT
from tools import memory_tool
from utils.logger import logger

class CareerAgent(BaseAgent):
    """Agent providing career coaching, resume feedback, and interview preparation advice."""
    
    def __init__(self) -> None:
        super().__init__(
            name="Career Agent",
            system_prompt=CAREER_AGENT_SYSTEM_PROMPT
        )

    def run_with_memory(self, prompt: str, context: Optional[str] = None) -> str:
        """
        Runs the career agent, fetching user career preferences from memory if available.
        
        Args:
            prompt (str): User query.
            context (Optional[str]): Extracted resume contents or other metadata.
            
        Returns:
            str: Coaching response.
        """
        # Fetch user profile/preferences from persistent memory
        retrieved_profile = memory_tool.execute({"action": "retrieve", "key": "user_profile"})
        
        profile_context = ""
        if retrieved_profile.get("status") == "success" and retrieved_profile.get("result"):
            profile_context = f"Saved User Profile & Goals:\n{retrieved_profile.get('result')}\n"
            
        combined_context = f"{profile_context}\n{context or ''}".strip()
        
        return self.run(prompt=prompt, context=combined_context)
