"""
Learning Agent for LaunchPad Bot.
Responsible for building personalized learning roadmaps and suggestions.
"""

from typing import Optional
from agents.base_agent import BaseAgent
from ai.prompts import LEARNING_AGENT_SYSTEM_PROMPT
from tools import memory_tool, notes_tool
from utils.logger import logger

class LearningAgent(BaseAgent):
    """Agent that creates roadmap guides, resource lists, and weekly schedules."""
    
    def __init__(self) -> None:
        super().__init__(
            name="Learning Agent",
            system_prompt=LEARNING_AGENT_SYSTEM_PROMPT
        )

    def run_with_memory(self, prompt: str, context: Optional[str] = None) -> str:
        """
        Runs the learning agent, grounding it with saved goals and session notes.
        
        Args:
            prompt (str): User request.
            context (Optional[str]): Additional manual context.
            
        Returns:
            str: Agent roadmap response.
        """
        # 1. Fetch persistent goals
        retrieved_goals = memory_tool.execute({"action": "retrieve", "key": "learning_goals"})
        goals_str = ""
        if retrieved_goals.get("status") == "success" and retrieved_goals.get("result"):
            goals_str = f"Saved Learning Goals:\n{retrieved_goals.get('result')}\n"
            
        # 2. Fetch session notes
        retrieved_notes = notes_tool.execute({"action": "get"})
        notes_str = ""
        if retrieved_notes.get("status") == "success" and retrieved_notes.get("result"):
            notes_str = f"Current Session Notes:\n{retrieved_notes.get('result')}\n"
            
        combined_context = f"{goals_str}\n{notes_str}\n{context or ''}".strip()
        
        return self.run(prompt=prompt, context=combined_context)
