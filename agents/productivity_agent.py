"""
Productivity Agent for LaunchPad Bot.
Responsible for task prioritization, time blocking, and checklists.
"""

from typing import Optional
from agents.base_agent import BaseAgent
from ai.prompts import PRODUCTIVITY_AGENT_SYSTEM_PROMPT
from tools import memory_tool, notes_tool
from utils.logger import logger

class ProductivityAgent(BaseAgent):
    """Agent that organizes time, builds planners, and blocks schedules."""
    
    def __init__(self) -> None:
        super().__init__(
            name="Productivity Agent",
            system_prompt=PRODUCTIVITY_AGENT_SYSTEM_PROMPT
        )

    def run_with_memory(self, prompt: str, context: Optional[str] = None) -> str:
        """
        Runs the agent, drawing context from saved tasks and current session notes.
        
        Args:
            prompt (str): User request.
            context (Optional[str]): Manual context.
            
        Returns:
            str: Agent productivity plan.
        """
        # 1. Fetch saved task records
        retrieved_tasks = memory_tool.execute({"action": "retrieve", "key": "tasks"})
        tasks_str = ""
        if retrieved_tasks.get("status") == "success" and retrieved_tasks.get("result"):
            tasks_str = f"Saved Task Registry:\n{retrieved_tasks.get('result')}\n"
            
        # 2. Fetch session notes (like reminders/priorities added in this session)
        retrieved_notes = notes_tool.execute({"action": "get"})
        notes_str = ""
        if retrieved_notes.get("status") == "success" and retrieved_notes.get("result"):
            notes_str = f"Current Session Notes/Reminders:\n{retrieved_notes.get('result')}\n"
            
        combined_context = f"{tasks_str}\n{notes_str}\n{context or ''}".strip()
        
        return self.run(prompt=prompt, context=combined_context)
