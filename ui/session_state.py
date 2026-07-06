"""Centralized Streamlit session-state initialization for LaunchPad Bot."""

from typing import Any, Dict

import streamlit as st

from agents.coordinator_agent import CoordinatorAgent
from utils.logger import logger


def initialize_session_state() -> None:
    """Initialize the shared UI and workflow state once per session."""
    defaults: Dict[str, Any] = {
        "messages": [],
        "coordinator": None,
        "uploaded_file": None,
        "active_agents": [],
        "tools_used": [],
        "execution_timeline": [],
    }

    for key, default in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = default

    if st.session_state.get("coordinator") is None:
        try:
            st.session_state.coordinator = CoordinatorAgent()
        except Exception as exc:  # pragma: no cover - defensive UI setup
            logger.error(f"Failed to initialize CoordinatorAgent: {exc}")
            st.session_state.coordinator = None
