"""
Coordinator Agent for LaunchPad Bot.
Orchestrates deterministic intent routing, specialist execution,
and synthesis into a cohesive final response.
"""

from typing import Any, Dict, List, Optional

import streamlit as st

from agents.base_agent import BaseAgent
from agents.career_agent import CareerAgent
from agents.document_agent import DocumentAgent
from agents.finance_agent import FinanceAgent
from agents.learning_agent import LearningAgent
from agents.productivity_agent import ProductivityAgent
from ai.gemini_client import generate_response
from ai.prompts import COORDINATOR_SYSTEM_PROMPT
from utils.logger import logger


class CoordinatorAgent(BaseAgent):
    """The orchestration layer for the multi-agent concierge."""

    def __init__(self) -> None:
        super().__init__(
            name="Coordinator Agent",
            system_prompt=COORDINATOR_SYSTEM_PROMPT,
        )
        self.career_agent = CareerAgent()
        self.learning_agent = LearningAgent()
        self.productivity_agent = ProductivityAgent()
        self.finance_agent = FinanceAgent()
        self.document_agent = DocumentAgent()

    def _dedupe_agents(self, agents: List[str]) -> List[str]:
        ordered: List[str] = []
        for agent in agents:
            if agent not in ordered:
                ordered.append(agent)
        return ordered

    def classify_intent(self, prompt: str) -> Dict[str, Any]:
        """Route the request using deterministic keyword and intent detection."""
        logger.info(f"Classifying intent for user prompt: '{prompt}'")

        prompt_lower = (prompt or "").lower()
        selected_agents: List[str] = []
        requires_file = False

        if any(keyword in prompt_lower for keyword in ["resume", "pdf", "certificate", "upload", "document"]):
            selected_agents.append("Document")
            requires_file = True

        if any(keyword in prompt_lower for keyword in ["interview", "placement", "job", "career", "offer", "recruit", "cts", "tcs", "cognizant", "accenture", "infosys", "wipro", "capgemini", "hcl", "ibm"]):
            selected_agents.append("Career")

        if any(keyword in prompt_lower for keyword in ["study", "learn", "roadmap", "course", "practice", "java", "python", "dsa", "skill", "revision"]):
            selected_agents.append("Learning")

        if any(keyword in prompt_lower for keyword in ["schedule", "plan", "todo", "calendar", "task", "routine", "daily", "week", "timeline", "roadmap"]):
            selected_agents.append("Productivity")

        if any(keyword in prompt_lower for keyword in ["budget", "salary", "expense", "saving", "money", "spend", "finance"]):
            selected_agents.append("Finance")

        if not selected_agents:
            selected_agents = ["Career", "Learning", "Productivity"]

        return {
            "agents": self._dedupe_agents(selected_agents),
            "rationale": "Deterministic keyword and intent routing.",
            "requires_file": requires_file,
        }

    def run_concierge(self, prompt: str, file_path: Optional[str] = None) -> str:
        """Orchestrate the specialist agents and synthesize a final response."""
        logger.info("Starting concierge execution flow...")

        st.session_state.active_agents = []
        st.session_state.tools_used = []
        st.session_state.execution_timeline = [
            {"agent": "Coordinator", "step": "Intent Identified", "status": "complete"}
        ]

        classification = self.classify_intent(prompt)
        selected_agent_names = list(classification.get("agents", []))
        requires_file = bool(classification.get("requires_file", False))

        if file_path and "Document" not in selected_agent_names:
            selected_agent_names.insert(0, "Document")

        agent_outputs: Dict[str, str] = {}
        document_context = ""
        executed_agents: List[str] = []

        if ("Document" in selected_agent_names or requires_file) and file_path:
            logger.info(f"Routing to Document Agent with file: {file_path}")
            try:
                doc_output = self.document_agent.process_document(file_path, user_prompt=prompt)
                agent_outputs["Document Agent"] = doc_output
                executed_agents.append("Document Agent")
                st.session_state.execution_timeline.append(
                    {"agent": "Document Agent", "step": "Resume Parsed", "status": "complete"}
                )
                document_context = doc_output
            except Exception as exc:
                logger.error(f"Document Agent execution failed: {exc}")
                agent_outputs["Document Agent"] = "Document processing could not be completed. Please try again with a valid PDF or document."
                executed_agents.append("Document Agent")
                st.session_state.execution_timeline.append(
                    {"agent": "Document Agent", "step": "Resume Parsed", "status": "error"}
                )

        for name in selected_agent_names:
            if name == "Document":
                continue

            agent_name_lower = name.lower().strip()
            logger.info(f"Routing to: {name} Agent")

            try:
                if agent_name_lower == "career":
                    out = self.career_agent.run_with_memory(prompt, context=document_context)
                    agent_outputs["Career Agent"] = out
                    executed_agents.append("Career Agent")
                    st.session_state.execution_timeline.append(
                        {"agent": "Career Agent", "step": "Career Analysis Complete", "status": "complete"}
                    )
                elif agent_name_lower == "learning":
                    out = self.learning_agent.run_with_memory(prompt, context=document_context)
                    agent_outputs["Learning Agent"] = out
                    executed_agents.append("Learning Agent")
                    st.session_state.execution_timeline.append(
                        {"agent": "Learning Agent", "step": "Study Roadmap Generated", "status": "complete"}
                    )
                elif agent_name_lower == "productivity":
                    out = self.productivity_agent.run_with_memory(prompt, context=document_context)
                    agent_outputs["Productivity Agent"] = out
                    executed_agents.append("Productivity Agent")
                    st.session_state.execution_timeline.append(
                        {"agent": "Productivity Agent", "step": "Daily Plan Created", "status": "complete"}
                    )
                elif agent_name_lower == "finance":
                    out = self.finance_agent.run_with_memory(prompt, context=document_context)
                    agent_outputs["Finance Agent"] = out
                    executed_agents.append("Finance Agent")
                    st.session_state.execution_timeline.append(
                        {"agent": "Finance Agent", "step": "Budget Review Complete", "status": "complete"}
                    )
                else:
                    logger.warning(f"Unknown specialist agent requested: {name}")
            except Exception as exc:
                logger.error(f"Failed to execute specialist agent {name}: {exc}")
                agent_outputs[f"{name} Agent"] = f"The {name} specialist could not complete the request. Please try again."
                executed_agents.append(f"{name} Agent")
                st.session_state.execution_timeline.append(
                    {"agent": f"{name} Agent", "step": "Execution Failed", "status": "error"}
                )

        st.session_state.active_agents = self._dedupe_agents(executed_agents)
        st.session_state.tools_used = list(dict.fromkeys(st.session_state.get("tools_used", [])))

        if not agent_outputs:
            return "LaunchPad Bot could not determine a suitable action. Please rephrase your request."

        logger.info(f"Synthesizing outputs from {len(agent_outputs)} agents...")
        synthesis_prompt = f"""
        You are the Coordinator Agent. Synthesize the specialist outputs into a concise, premium markdown report.

        User Request: "{prompt}"

        Specialist Agent Outputs:
        """
        for agent_name, output in agent_outputs.items():
            synthesis_prompt += f"\n--- {agent_name} Output ---\n{output}\n"

        synthesis_prompt += """
        Guidelines:
        1. Keep the tone supportive and professional.
        2. Combine repetitive points.
        3. Present a clear action plan.
        4. Use short headings and bullet points.
        5. Avoid raw system markers.
        """

        try:
            final_response = generate_response(
                prompt=synthesis_prompt,
                system_instruction="You are a professional campus-to-career concierge merging specialist findings.",
            )
            logger.info("Concierge execution flow completed successfully.")
            return final_response or "LaunchPad Bot completed the workflow, but the final response was empty."
        except Exception as exc:
            logger.error(f"Response synthesis failed, returning a fallback response: {exc}")
            fallback_response = "### Action Plan\n\n"
            for agent_name, output in agent_outputs.items():
                fallback_response += f"#### {agent_name}\n{output}\n\n"
            return fallback_response
