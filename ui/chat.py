"""
Chat Interface UI module for LaunchPad Bot.
Renders chat logs, prompts, thinking spinners, metadata tags, and calls the Coordinator.
"""

import datetime

import streamlit as st

from app.config import Config, ConfigError
from memory import session_memory
from ui.session_state import initialize_session_state
from utils.logger import logger

initialize_session_state()

def render_chat_interface() -> None:
    """
    Renders the interactive chat logs and user input.
    """
    st.header("💬 Conversation Stream")
    initialize_session_state()
        
    # 1. Render Chat History
    for msg in st.session_state.messages:
        role = msg["role"]
        content = msg["content"]
        timestamp = msg.get("timestamp", "")
        agents = msg.get("agents", [])
        tools = msg.get("tools", [])

        with st.chat_message(role):
            st.markdown(content)

            if role == "assistant":
                if agents:
                    st.caption(f"🤖 **Agents:** {', '.join(agents)}")
                if tools:
                    st.caption(f"🛠️ **Tools:** {', '.join(tools)}")
                st.caption(f"⏱️ *Sent at {timestamp}*")
                
    # 2. Input Box
    user_query = st.chat_input("Ask a question, request a budget, or coordinate career learning...")
    
    if user_query:
        # Check for empty queries
        clean_query = user_query.strip()
        if not clean_query:
            st.warning("Please type a valid prompt.")
            st.stop()
            
        time_now = datetime.datetime.now().strftime("%I:%M %p")
        st.session_state.messages.append({
            "role": "user",
            "content": clean_query,
            "timestamp": time_now,
        })
        
        # Render the user chat message immediately
        with st.chat_message("user"):
            st.markdown(clean_query)
            
        # 3. Call Coordinator and run routing pipeline
        with st.chat_message("assistant"):
            try:
                Config.get_api_key()
            except ConfigError as ce:
                st.error("⚠️ Google API Key is missing.")
                st.info("Set GOOGLE_API_KEY in your .env file and restart the app.")
                logger.error(f"Execution blocked: {ce}")
                st.stop()

            if st.session_state.coordinator is None:
                st.error("The coordinator is unavailable. Please restart the app.")
                st.stop()

            timeline = st.container()
            with timeline:
                timeline_steps = st.session_state.get("execution_timeline", [])
                if not timeline_steps:
                    timeline_steps = [
                        {"agent": "Coordinator", "step": "Intent Identified", "status": "complete"},
                        {"agent": "Document Agent", "step": "Resume Parsed", "status": "pending"},
                        {"agent": "Career Agent", "step": "Career Analysis Complete", "status": "pending"},
                        {"agent": "Learning Agent", "step": "Study Roadmap Generated", "status": "pending"},
                        {"agent": "Productivity Agent", "step": "Daily Plan Created", "status": "pending"},
                        {"agent": "Final", "step": "Final Response", "status": "pending"},
                    ]

                for entry in timeline_steps:
                    status = entry.get("status", "pending")
                    icon = "✔" if status == "complete" else "⚠" if status == "error" else "•"
                    st.caption(f"{icon} {entry.get('agent', 'Coordinator')} — {entry.get('step', '')}")

            status_box = st.status("Processing your concierge request...", expanded=True)

            try:
                uploaded_file_path = session_memory.get_variable("uploaded_file_path")
                status_box.write("🧠 Determining the best specialist team...")
                response_text = st.session_state.coordinator.run_concierge(
                    prompt=clean_query,
                    file_path=uploaded_file_path,
                )

                status_box.write("✨ Preparing the final response...")
                status_box.update(label="Request processed successfully ✅", state="complete", expanded=False)

                st.markdown(response_text)

                active_agents = st.session_state.get("active_agents", [])
                tools_used = st.session_state.get("tools_used", [])

                if active_agents:
                    st.caption(f"🤖 **Agents:** {', '.join(active_agents)}")
                if tools_used:
                    st.caption(f"🛠️ **Tools:** {', '.join(tools_used)}")
                st.caption(f"⏱️ *Sent at {time_now}*")

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response_text,
                    "agents": active_agents,
                    "tools": tools_used,
                    "timestamp": time_now,
                })
                st.rerun()

            except Exception as ex:
                status_box.update(label="Processing failed ❌", state="error", expanded=True)
                st.error("The concierge could not complete the request. Please try again.")
                logger.error(f"Error during run_concierge: {ex}")
