# LaunchPad Bot 🚀

## Your AI Concierge for a Smooth Journey from Campus to Career

> **Kaggle AI Agents: Intensive Vibe Coding Capstone**  
> **Track:** Concierge Agents

---

## Current Status: Setup Complete 🛠️

Step 1: Environment & Project Setup has been successfully completed. The project structure has been generated, configuration templates are ready, and packages are listed in `requirements.txt`.

---

## Overview

LaunchPad Bot is a privacy-first **multi-agent AI concierge** designed for final-year students, fresh graduates, and early-career professionals.

Instead of using multiple apps for career planning, learning, productivity, budgeting, and document management, users interact with one intelligent assistant that coordinates specialized AI agents.

---

## Key Features

- 🎯 Career guidance
- 📚 Personalized learning roadmap
- 📅 Daily planner & task prioritization
- 💰 Budget planning
- 📄 PDF document understanding
- 🤖 Multi-agent orchestration
- 🔒 Privacy-first memory

---

## Project Structure

```text
LaunchPad-Bot/
├── app/                  # Configuration, Constants, Routing
├── agents/               # Coordinator and Specialist Agents
├── tools/                # MCP-compatible tools
├── memory/               # Session and SQLite Persistent Memory
├── ui/                   # Streamlit Frontend Pages
├── utils/                # Helper utilities, prompt templates, loggers
├── docs/                 # Blueprint and Design Documents
├── tests/                # Unit and Integration Tests
├── assets/               # Media and diagrams
├── main.py               # Streamlit application entrypoint
├── requirements.txt      # Project dependencies
├── .env.example          # Environment variable template
└── README.md             # This readme
```

---

## Installation & Running

1. **Set up virtual environment:**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # macOS/Linux
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment:**
   Copy `.env.example` to `.env` and fill in your Gemini API key:
   ```text
   GOOGLE_API_KEY=YOUR_GEMINI_API_KEY
   MODEL_NAME=gemini-2.5-flash
   ```

4. **Run LaunchPad Bot:**
   ```bash
   streamlit run main.py
   ```

---

## Documentation

See the `docs/` folder for details:
- `01_Project_Blueprint.md`
- `02_SYSTEM_ARCHITECTURE.md`
- `03_TECHNICAL_IMPLEMENTATION_PLAN.md`
- `04_DEVELOPMENT_ROADMAP.md`
- `05_AGENT_DESIGN.md`
- `06_MCP_TOOLS.md`
