"""
Finance Agent for LaunchPad Bot.
Responsible for budget planning, expense summaries, and savings calculations.
"""

from typing import Optional
from agents.base_agent import BaseAgent
from ai.prompts import FINANCE_AGENT_SYSTEM_PROMPT
from tools import memory_tool, calculator_tool
from utils.logger import logger

class FinanceAgent(BaseAgent):
    """Agent that advises on budgets, expenses, and savings plans."""
    
    def __init__(self) -> None:
        super().__init__(
            name="Finance Agent",
            system_prompt=FINANCE_AGENT_SYSTEM_PROMPT
        )

    def run_with_memory(self, prompt: str, context: Optional[str] = None) -> str:
        """
        Runs the agent, utilizing persistent budget context if available.
        
        Args:
            prompt (str): User request.
            context (Optional[str]): Manual context.
            
        Returns:
            str: Financial planning response.
        """
        # Fetch user's saved budget data
        retrieved_budget = memory_tool.execute({"action": "retrieve", "key": "budget_data"})
        budget_str = ""
        if retrieved_budget.get("status") == "success" and retrieved_budget.get("result"):
            budget_str = f"Current Saved Budget & Expenses:\n{retrieved_budget.get('result')}\n"
            
        combined_context = f"{budget_str}\n{context or ''}".strip()
        
        return self.run(prompt=prompt, context=combined_context)
