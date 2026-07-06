# 02_SYSTEM_ARCHITECTURE.md

# LaunchPad Bot - System Architecture

> **Project:** LaunchPad Bot\
> **Track:** Concierge Agents\
> **Architecture Version:** 1.0

------------------------------------------------------------------------

# 1. Architecture Overview

LaunchPad Bot follows a **multi-agent architecture** instead of relying
on a single LLM prompt.

A central **Coordinator Agent** receives every user request, identifies
the user's intent, selects the required specialist agents, invokes the
appropriate tools, combines their outputs, and returns a single coherent
response.

This modular approach makes the system easier to maintain, extend,
debug, and explain.

------------------------------------------------------------------------

# 2. High-Level Architecture

``` text
                        USER
                          │
                          ▼
                 Streamlit Web Interface
                          │
                          ▼
                 Coordinator Agent (Brain)
                          │
      ┌──────────┬──────────┬──────────┬──────────┬──────────┐
      ▼          ▼          ▼          ▼          ▼
 Career      Learning   Productivity Finance   Document
  Agent        Agent        Agent       Agent      Agent
      │          │            │           │          │
      └──────────┴────────────┴───────────┴──────────┘
                          │
                    MCP Tool Layer
      ┌────────┬────────┬────────┬────────┬────────┐
      ▼        ▼        ▼        ▼        ▼
   PDF Tool Calculator Memory  Notes  File System
                          │
                          ▼
                      Gemini Model
                          │
                          ▼
                     Final Response
```

------------------------------------------------------------------------

# 3. System Components

## User Interface

Responsibilities

-   Accept user prompts
-   Upload PDF files
-   Display responses
-   Show active agent(s)
-   Maintain conversation history

Technology

-   Streamlit

------------------------------------------------------------------------

## Coordinator Agent

Purpose

Acts as the decision-making brain of the system.

Responsibilities

-   Understand user intent
-   Classify the request
-   Decide which agents are required
-   Invoke agents
-   Merge responses
-   Return final output

Example

User:

"I have an interview next week. Here's my resume."

Coordinator decides:

-   Career Agent
-   Learning Agent
-   Productivity Agent

------------------------------------------------------------------------

# 4. Specialist Agents

## Career Agent

### Purpose

Assist users with career growth.

Responsibilities

-   Resume review
-   Interview preparation
-   Skill gap analysis
-   Career roadmap
-   Certification suggestions

Input

-   User query
-   Resume
-   Preferences

Output

-   Career advice
-   Action plan

Uses

-   PDF Tool
-   Memory Tool

------------------------------------------------------------------------

## Learning Agent

Purpose

Generate personalized learning plans.

Responsibilities

-   Learning roadmap
-   Weekly schedule
-   Skill recommendations
-   Progress suggestions

Uses

-   Memory Tool
-   Notes Tool

------------------------------------------------------------------------

## Productivity Agent

Purpose

Improve daily productivity.

Responsibilities

-   Prioritize tasks
-   Daily planner
-   Time blocking
-   Smart checklists

Uses

-   Notes Tool
-   Memory Tool

------------------------------------------------------------------------

## Finance Agent

Purpose

Help users manage personal finances.

Responsibilities

-   Monthly budget
-   Savings suggestions
-   Expense categorization
-   Bill reminders

Uses

-   Calculator Tool
-   Memory Tool

------------------------------------------------------------------------

## Document Agent

Purpose

Understand uploaded documents.

Supported Documents

-   Resume
-   Offer Letter
-   Interview Email
-   Bills
-   Certificates

Responsibilities

-   Read PDFs
-   Extract structured information
-   Generate summaries
-   Pass extracted information to other agents

Uses

-   PDF Tool
-   File Tool

------------------------------------------------------------------------

# 5. MCP Tool Layer

## PDF Tool

Purpose

Extract text from uploaded PDFs.

Input

PDF file

Output

Clean extracted text

------------------------------------------------------------------------

## Calculator Tool

Purpose

Perform calculations.

Examples

-   Budget
-   Savings
-   Percentages

------------------------------------------------------------------------

## Memory Tool

Purpose

Store user-approved preferences.

Stores

-   Learning goals
-   Budget
-   Preferred technologies
-   Career goals

------------------------------------------------------------------------

## Notes Tool

Purpose

Maintain temporary notes during a session.

------------------------------------------------------------------------

## File Tool

Purpose

Manage uploaded files.

Functions

-   Save
-   Read
-   Delete
-   Retrieve

------------------------------------------------------------------------

# 6. Memory Architecture

## Session Memory

Stores information only during the active conversation.

Examples

-   Current uploaded resume
-   Current interview company

------------------------------------------------------------------------

## Long-Term Memory

Stores user-approved information.

Examples

-   Preferred learning style
-   Career interests
-   Budget goals

------------------------------------------------------------------------

# 7. Request Flow

Example Request

"I have a CTS interview in three weeks. Create a preparation plan."

Flow

1.  User sends request.
2.  Coordinator detects "career preparation".
3.  Coordinator activates:
    -   Career Agent
    -   Learning Agent
    -   Productivity Agent
4.  Agents process independently.
5.  Coordinator merges outputs.
6.  Response is returned.

------------------------------------------------------------------------

# 8. Error Handling

Coordinator handles:

-   Invalid files
-   Empty inputs
-   Agent failures
-   Tool failures
-   Model timeout

Fallback Strategy

If one specialist agent fails, the Coordinator still returns results
from the remaining agents with a graceful notification.

------------------------------------------------------------------------

# 9. Security Architecture

Security Principles

-   Explicit user consent before storing information
-   API keys stored in `.env`
-   No secrets committed to GitHub
-   Local storage for personal information (MVP)
-   Minimal data retention

------------------------------------------------------------------------

# 10. Folder Responsibilities

``` text
app/         -> Application entry and routing
agents/      -> All AI agents
tools/       -> MCP-compatible tools
memory/      -> Session and long-term memory
ui/          -> Streamlit interface
utils/       -> Shared helper functions
assets/      -> Images and diagrams
docs/        -> Documentation
tests/       -> Unit tests
```

------------------------------------------------------------------------

# 11. Scalability

Future improvements

-   Redis session cache
-   Vector database
-   Authentication
-   Multi-user support
-   Cloud deployment
-   Calendar integration
-   Email integration
-   Voice interface

------------------------------------------------------------------------

# 12. Why Multi-Agent?

Compared with a single chatbot, a multi-agent system offers:

-   Better separation of responsibilities
-   Easier debugging
-   Improved scalability
-   Clearer reasoning flow
-   Easier addition of new features
-   More maintainable architecture

------------------------------------------------------------------------

# 13. Architecture Summary

LaunchPad Bot is built around a Coordinator Agent that orchestrates
multiple specialist agents and tool calls. This design keeps the
application modular, extensible, and aligned with modern AI agent
engineering practices while remaining suitable for a polished MVP.
