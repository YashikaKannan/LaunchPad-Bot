"""
Sidebar UI module for LaunchPad Bot.
Renders control elements, consent toggles, file upload, and active agent statuses.
"""

import os

import streamlit as st

from memory import persistent_memory, session_memory
from tools import file_tool
from ui.session_state import initialize_session_state
from utils.logger import logger

initialize_session_state()

def render_sidebar() -> None:
    """
    Renders the Streamlit sidebar controls.
    """
    initialize_session_state()

    st.sidebar.title("🛠️ Control Center")
    st.sidebar.markdown("---")
    
    # 1. User Storage Consent Toggle
    st.sidebar.subheader("🔒 Privacy & Memory")
    consent_status = persistent_memory.has_consent()
    
    # Render toggle based on database value
    new_consent = st.sidebar.toggle(
        "Enable Persistent Memory",
        value=consent_status,
        help="Permits the system to store profiles, tasks, and budgets securely in a local database."
    )
    
    if new_consent != consent_status:
        try:
            persistent_memory.set_consent(new_consent)
            if new_consent:
                st.sidebar.success("Persistent memory activated! 🎉")
            else:
                st.sidebar.warning("Memory disabled. All database records purged. 🗑️")
        except Exception as e:
            st.sidebar.error(f"Failed to update consent settings: {e}")
            
    st.sidebar.markdown("---")
    
    # 2. File Upload for PDF Parsing
    st.sidebar.subheader("📄 Document Upload")
    uploaded_file = st.sidebar.file_uploader(
        "Upload Resume or Document (PDF)",
        type=["pdf"],
        help="Upload a PDF file to analyze it for resume advice or learning roadmap generation."
    )
    
    if uploaded_file is not None:
        cached_path = session_memory.get_variable("uploaded_file_path")
        if not cached_path or os.path.basename(cached_path) != uploaded_file.name:
            with st.spinner("Saving document locally..."):
                save_res = file_tool.execute({
                    "action": "save",
                    "file_name": uploaded_file.name,
                    "content": uploaded_file.getvalue(),
                })
                if save_res.get("status") == "success":
                    file_path = save_res.get("result")
                    session_memory.set_variable("uploaded_file_path", file_path)
                    st.session_state.uploaded_file = uploaded_file.name
                    st.sidebar.success(f"Uploaded: {uploaded_file.name} ✅")
                else:
                    st.sidebar.error(f"Upload failed: {save_res.get('error')}")
    else:
        if session_memory.get_variable("uploaded_file_path"):
            old_path = session_memory.get_variable("uploaded_file_path")
            if old_path:
                file_name = os.path.basename(old_path)
                file_tool.execute({"action": "delete", "file_name": file_name})
            session_memory.set_variable("uploaded_file_path", None)
            st.session_state.uploaded_file = None
            
    st.sidebar.markdown("---")
    
    # 3. Visual Specialist Agent Status
    st.sidebar.subheader("🤖 Active Specialist Agents")
    
    # Retrieve which agents were active in the last query
    active_agents = st.session_state.get("active_agents", session_memory.get_variable("active_agents", []))
    
    agents = {
        "Document Agent": "📄",
        "Career Agent": "💼",
        "Learning Agent": "📚",
        "Productivity Agent": "📅",
        "Finance Agent": "💰"
    }
    
    for agent_name, emoji in agents.items():
        is_active = agent_name in active_agents or (agent_name == "Document Agent" and uploaded_file is not None)
        status_label = "Active 🟢" if is_active else "Idle ⚪"
        st.sidebar.markdown(f"{emoji} **{agent_name}** - *{status_label}*")
        
    st.sidebar.markdown("---")
    
    # 4. Actions
    st.sidebar.subheader("⚙️ Actions")
    if st.sidebar.button("Clear Chat Session", use_container_width=True):
        st.session_state.messages = []
        st.session_state.active_agents = []
        st.session_state.tools_used = []
        st.session_state.execution_timeline = []
        session_memory.clear_session()
        st.rerun()
