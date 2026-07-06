"""
Home Page UI module for LaunchPad Bot.
Renders branding, capabilities grid, and security/privacy information.
"""

import streamlit as st

def render_home_page() -> None:
    """
    Renders the dashboard homepage containing branding and feature information.
    """
    # 1. Branding Header
    st.markdown(
        """
        <div style="text-align: center; padding: 2rem 0rem;">
            <h1 style="font-size: 3rem; margin-bottom: 0.5rem;">🚀 LaunchPad Bot</h1>
            <p style="font-size: 1.25rem; color: #888888;">
                Your Personal AI Concierge for a Seamless Journey from Campus to Career
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )
    
    st.markdown("---")
    
    # 2. Capabilities Section
    st.header("🎯 Core Capabilities")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(
            """
            ### 💼 Career Guidance
            - **Resume Optimization**: Upload your resume to identify phrasing improvements and structural corrections.
            - **Interview Roadmaps**: Receive personalized interview checklists based on target roles.
            - **Skill-Gap Analysis**: Highlight skills you need to learn to match industry benchmarks.
            
            ### 📚 Learning Planner
            - **Personalized Roadmaps**: Generate study schedules customized for your target timelines.
            - **Study Milestones**: Structured weekly goals to keep you on track.
            - **Resource Curation**: Suggest study links, books, and resources.
            """
        )
        
    with col2:
        st.markdown(
            """
            ### 📅 Productivity Planner
            - **Daily Time Blocking**: Build highly structured daily planners.
            - **Task Prioritization**: Reorganize checklists using urgency matrices.
            - **Focus Reminders**: Integrate temporary reminders directly into schedules.
            
            ### 💰 Finance Advisor
            - **Monthly Budgets**: Construct custom cash-flow breakdowns.
            - **Expense Analysis**: Organize lists of expenses into logical categories.
            - **Savings Calculators**: Query estimated savings balances using precise math tools.
            """
        )
        
    st.markdown("---")
    
    # 3. Privacy Notice
    st.header("🔒 Privacy & Memory Control")
    st.info(
        "LaunchPad Bot is engineered with a privacy-first local architecture. "
        "We do not leak your personal configurations or files to external clouds."
    )
    
    st.markdown(
        """
        *   **No Silent Logging**: LaunchPad Bot will **never** store your budgets, goals, or tasks without your active consent.
        *   **Local Persistence**: All persistent memory is written to a secure SQLite database file residing solely on your device.
        *   **Instant Purge**: Toggling off 'Enable Persistent Memory' in the sidebar or clicking 'Clear Chat Session' wipes all persistent files and records immediately.
        *   **Temporary Session Cache**: Uploaded files and study notes are cached strictly for the duration of the current tab session.
        """
    )
    
    st.markdown("---")
    
    st.caption(
        "💡 **Quick Start tip:** Toggle on **Enable Persistent Memory** in the sidebar, "
        "upload your resume, and try asking: *'Review my resume and build a 4-week study plan for a software engineer role'*"
    )
