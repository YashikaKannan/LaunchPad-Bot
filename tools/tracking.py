"""Utility helpers for recording actual tool execution in the active session."""

import streamlit as st

from memory import session_memory


def register_tool_usage(tool_name: str) -> None:
    """Record a tool as used in UI state and workflow memory."""
    if "tools_used" not in st.session_state:
        st.session_state.tools_used = []

    if tool_name not in st.session_state.tools_used:
        st.session_state.tools_used.append(tool_name)

    session_memory.set_variable("tools_used", list(st.session_state.tools_used))
