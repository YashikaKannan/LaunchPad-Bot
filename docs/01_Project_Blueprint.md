# LaunchPad Bot

## Your AI Concierge for a Smooth Journey from Campus to Career

> **Track:** Concierge Agents\
> **Competition:** Kaggle AI Agents: Intensive Vibe Coding Capstone\
> **Project Type:** Multi-Agent AI Concierge

------------------------------------------------------------------------

# 1. Vision

LaunchPad Bot is a privacy-first AI concierge designed for final-year
students, fresh graduates, and early-career professionals.

Instead of switching between multiple applications for learning, career
planning, task management, budgeting, and document organization, users
interact with one intelligent AI system.

A Coordinator Agent understands the user's request and delegates work to
specialized AI agents, each responsible for a specific domain.

The goal is not to build another chatbot, but an intelligent assistant
capable of planning, reasoning, using tools, and coordinating multiple
agents.

------------------------------------------------------------------------

# 2. Problem Statement

People transitioning from campus to their professional careers face many
responsibilities:

-   Placement preparation
-   Resume improvement
-   Interview scheduling
-   Daily task management
-   Skill development
-   Budget tracking
-   Managing important documents
-   Maintaining productivity

These activities are spread across many disconnected applications.

LaunchPad Bot combines them into one secure AI concierge.

------------------------------------------------------------------------

# 3. Objectives

## Primary Goal

Build a production-style Multi-Agent AI Concierge demonstrating modern
AI Agent concepts.

## Secondary Goals

-   Showcase AI Agent architecture
-   Demonstrate tool usage
-   Implement secure memory
-   Build a portfolio-ready project
-   Produce a complete Kaggle submission

------------------------------------------------------------------------

# 4. Target Users

-   Final-year students
-   Fresh graduates
-   Early-career professionals (0--5 years)

------------------------------------------------------------------------

# 5. Core Features (MVP)

## Career Guidance

-   Resume feedback
-   Interview preparation roadmap
-   Skill gap analysis
-   Career recommendations

## Learning Planner

-   Personalized learning plans
-   Weekly goals
-   Skill tracking
-   Course suggestions

## Productivity Planner

-   Daily planning
-   Task prioritization
-   Smart reminders
-   Time blocking

## Finance Planner

-   Monthly budgeting
-   Expense categorization
-   Savings suggestions
-   Bill reminders

## Document Intelligence

-   PDF upload
-   Information extraction
-   Action item generation
-   Routing extracted information to other agents

------------------------------------------------------------------------

# 6. Multi-Agent Architecture

## Coordinator Agent

Responsibilities: - Understand user intent - Select required agents -
Combine outputs - Return a unified response

## Career Agent

Handles: - Resume - Interviews - Job preparation - Certifications

## Learning Agent

Handles: - Roadmaps - Courses - Progress - Study planning

## Productivity Agent

Handles: - Planning - Scheduling - Priorities - Checklists

## Finance Agent

Handles: - Budget - Savings - Bills - Monthly planning

## Document Agent

Handles: - PDF reading - Data extraction - Summaries - Structured
outputs

------------------------------------------------------------------------

# 7. Example Workflow

User: "I have a CTS interview in 3 weeks and uploaded my resume."

Coordinator Agent

↓

Career Agent analyzes the resume.

↓

Learning Agent prepares a study roadmap.

↓

Productivity Agent creates a daily preparation schedule.

↓

Coordinator merges all responses.

↓

User receives one personalized action plan.

------------------------------------------------------------------------

# 8. Tool Layer (MCP)

Planned tools:

-   PDF Reader Tool
-   File Tool
-   Calculator Tool
-   Notes Tool
-   Memory Tool

Each agent invokes only the tools it needs.

------------------------------------------------------------------------

# 9. Memory Strategy

Only user-approved information is stored.

Examples: - Learning goals - Preferred interview date - Monthly budget -
User preferences

Users can clear stored data at any time.

------------------------------------------------------------------------

# 10. Security

-   User consent before storing data
-   Environment variables for API keys
-   Local storage for personal information
-   No secrets committed to Git
-   Minimal data retention

------------------------------------------------------------------------

# 11. Proposed Technology Stack

Backend - Python

AI - Google Gemini - Google ADK

Tools - MCP

Frontend - Streamlit

Database - SQLite (MVP)

Utilities - python-dotenv - PyPDF2 or pdfplumber

Version Control - Git - GitHub

------------------------------------------------------------------------

# 12. High-Level Project Structure

``` text
LaunchPad-Bot/
│
├── app/
├── agents/
├── tools/
├── memory/
├── ui/
├── utils/
├── assets/
├── docs/
├── tests/
├── main.py
├── requirements.txt
├── README.md
└── .env.example
```

------------------------------------------------------------------------

# 13. Deliverables

-   Working application
-   Public GitHub repository
-   README
-   Architecture diagram
-   Screenshots
-   YouTube demo (≤5 min)
-   Kaggle write-up

------------------------------------------------------------------------

# 14. Competition Concepts

This project aims to demonstrate:

-   Multi-Agent System (ADK)
-   MCP Tool Integration
-   Security Features
-   Agent Skills
-   Deployability

------------------------------------------------------------------------

# 15. Future Enhancements

-   Voice interaction
-   Calendar integration
-   Email drafting
-   Mobile application
-   Cloud deployment
-   Team collaboration
-   Analytics dashboard

------------------------------------------------------------------------

# 16. Success Criteria

A successful LaunchPad Bot should:

-   Route requests to the correct agent
-   Use tools where appropriate
-   Produce actionable responses
-   Protect user data
-   Be easy to set up and demonstrate
-   Clearly showcase AI agent orchestration

------------------------------------------------------------------------

# 17. Project Motto

> **Launch your career. Organize your life.**
