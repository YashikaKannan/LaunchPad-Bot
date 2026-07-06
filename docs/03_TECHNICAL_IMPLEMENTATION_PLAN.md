# 03_TECHNICAL_IMPLEMENTATION_PLAN.md

# LaunchPad Bot -- Technical Implementation Plan

> Purpose: This document serves as the engineering blueprint for
> implementing LaunchPad Bot from scratch.

------------------------------------------------------------------------

# 1. Development Philosophy

Build a Minimum Viable Product (MVP) that is: - Modular - Easy to
understand - Easy to extend - Production-inspired - Well documented

Development order:

1.  Project setup
2.  Gemini connection
3.  Coordinator Agent
4.  Specialist Agents
5.  MCP Tools
6.  Memory
7.  Streamlit UI
8.  Testing
9.  Documentation

------------------------------------------------------------------------

# 2. Final Project Structure

``` text
LaunchPad-Bot/
│
├── app/
│   ├── config.py
│   ├── router.py
│   └── constants.py
│
├── agents/
│   ├── coordinator_agent.py
│   ├── career_agent.py
│   ├── learning_agent.py
│   ├── productivity_agent.py
│   ├── finance_agent.py
│   └── document_agent.py
│
├── tools/
│   ├── pdf_tool.py
│   ├── calculator_tool.py
│   ├── memory_tool.py
│   ├── notes_tool.py
│   └── file_tool.py
│
├── memory/
│   ├── session_memory.py
│   ├── persistent_memory.py
│   └── storage.py
│
├── ui/
│   ├── home.py
│   ├── sidebar.py
│   └── chat.py
│
├── utils/
│   ├── prompts.py
│   ├── logger.py
│   └── helpers.py
│
├── tests/
├── assets/
├── docs/
├── main.py
├── requirements.txt
├── .env.example
└── README.md
```

------------------------------------------------------------------------

# 3. Module Responsibilities

## app/

Application configuration and request routing.

## agents/

Contains all AI agent logic.

## tools/

Reusable tools invoked by agents.

## memory/

Session and long-term storage.

## ui/

Streamlit interface.

## utils/

Shared helper functions, prompts, logging.

------------------------------------------------------------------------

# 4. Coordinator Agent Design

Responsibilities: - Receive every user request. - Classify intent. -
Select specialist agents. - Execute agents. - Merge outputs. - Return
one final response.

Pseudo Flow:

``` text
Receive Request
      │
Detect Intent
      │
Select Agents
      │
Run Agents
      │
Collect Outputs
      │
Merge Results
      │
Respond to User
```

------------------------------------------------------------------------

# 5. Specialist Agent Responsibilities

## Career Agent

Functions: - review_resume() - create_interview_plan() -
identify_skill_gaps()

## Learning Agent

Functions: - generate_learning_plan() - recommend_resources()

## Productivity Agent

Functions: - prioritize_tasks() - build_daily_schedule()

## Finance Agent

Functions: - create_budget() - estimate_savings()

## Document Agent

Functions: - parse_pdf() - summarize_document() - extract_action_items()

------------------------------------------------------------------------

# 6. Tool Specifications

## PDF Tool

Input: - Uploaded PDF

Output: - Plain text - Structured metadata

## Calculator Tool

Supports: - Arithmetic - Percentages - Budget calculations

## Memory Tool

Supports: - Save - Read - Update - Delete

## Notes Tool

Stores temporary notes for the active session.

## File Tool

Handles upload, retrieval and deletion of files.

------------------------------------------------------------------------

# 7. Prompt Strategy

Each agent has: - Role definition - Objective - Constraints - Output
format

Example:

Career Agent Prompt

"You are an experienced career mentor. Provide structured, practical
advice, identify skill gaps, and return an actionable roadmap."

------------------------------------------------------------------------

# 8. Configuration

Environment variables:

``` text
GOOGLE_API_KEY=
MODEL_NAME=
DEBUG=False
```

Never commit secrets to GitHub.

------------------------------------------------------------------------

# 9. Error Handling

Handle: - Empty input - Invalid PDF - Missing API key - Tool failure -
LLM timeout

Fallback: Return a helpful message instead of crashing.

------------------------------------------------------------------------

# 10. Testing Plan

Unit Tests - Agents - Tools - Memory - Utilities

Integration Tests - End-to-end request flow - Multi-agent routing - PDF
processing

Manual Tests - Career query - Learning query - Finance query - Mixed
query - PDF upload

------------------------------------------------------------------------

# 11. Milestones

## Milestone 1

Project setup

## Milestone 2

Gemini integration

## Milestone 3

Coordinator Agent

## Milestone 4

Specialist agents

## Milestone 5

Tools

## Milestone 6

Memory

## Milestone 7

UI

## Milestone 8

Testing

## Milestone 9

Documentation

------------------------------------------------------------------------

# 12. Coding Standards

-   Type hints
-   Clear function names
-   Docstrings
-   Modular design
-   Logging
-   Reusable utilities
-   Consistent formatting

------------------------------------------------------------------------

# 13. Success Definition

The MVP is complete when:

-   User can chat with LaunchPad Bot.
-   Coordinator selects appropriate agents.
-   Agents use tools when required.
-   PDF uploads are processed.
-   Responses are actionable.
-   User data is handled securely.
-   Project is ready for demonstration and GitHub publication.
