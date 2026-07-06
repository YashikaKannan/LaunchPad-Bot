"""
Main entry point for the LaunchPad Bot Streamlit application.
Orchestrates sidebar options, navigation routing, and coordinates page rendering.
"""

import streamlit as st
from ui.sidebar import render_sidebar
from ui.home import render_home_page
from ui.chat import render_chat_interface
from app.config import Config, ConfigError
from utils.logger import logger

def main():
    """
    Bootstrap function initializing configurations and page components.
    """
    # 1. Page Configuration
    st.set_page_config(
        page_title="LaunchPad Bot",
        page_icon="🚀",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Check for API key presence and display global warning if missing (does not crash UI)
    try:
        Config.get_api_key()
    except ConfigError:
        st.warning(
            "⚠️ **API Configuration Missing**: Google API Key is not set. "
            "Please configure the `GOOGLE_API_KEY` environment variable in your `.env` file to chat."
        )

    # 2. Render Sidebar
    render_sidebar()
    
    # 3. Navigation Controls
    # Using a selectbox inside the sidebar for navigation
    st.sidebar.subheader("🧭 Navigation")
    current_page = st.sidebar.selectbox(
        "Choose Destination",
        ["Home & Features", "Agent Chat Stream"],
        help="Switch between the LaunchPad dashboard and the multi-agent chat interface."
    )
    
    # 4. Render Active Page Content
    if current_page == "Home & Features":
        render_home_page()
    elif current_page == "Agent Chat Stream":
        render_chat_interface()

if __name__ == "__main__":
    main()
