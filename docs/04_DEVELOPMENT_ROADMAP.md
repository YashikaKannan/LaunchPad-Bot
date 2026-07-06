# 04_DEVELOPMENT_ROADMAP.md

# LaunchPad Bot -- Development Roadmap

> Goal: Complete a polished MVP suitable for the Kaggle AI Agents
> Capstone.

------------------------------------------------------------------------

# Sprint Overview

  Sprint     Goal                  Status
  ---------- --------------------- --------
  Sprint 1   Project Setup         ☐
  Sprint 2   Core AI Integration   ☐
  Sprint 3   Multi-Agent System    ☐
  Sprint 4   MCP Tools             ☐
  Sprint 5   Memory Layer          ☐
  Sprint 6   User Interface        ☐
  Sprint 7   Testing               ☐
  Sprint 8   Submission Assets     ☐

------------------------------------------------------------------------

# Sprint 1 -- Project Setup

## Tasks

-   Create GitHub repository
-   Create project folders
-   Create Python virtual environment
-   Install dependencies
-   Configure `.env`
-   Connect Gemini API
-   Verify first successful LLM response

### Deliverables

-   Working project skeleton
-   Connected Gemini model

------------------------------------------------------------------------

# Sprint 2 -- Core AI Integration

## Coordinator Agent

### Tasks

-   Create coordinator class
-   Accept user prompt
-   Detect intent
-   Route request
-   Merge responses

### Test Cases

-   Career query
-   Finance query
-   Mixed query

------------------------------------------------------------------------

# Sprint 3 -- Specialist Agents

## Career Agent

Tasks

-   Resume advice
-   Interview roadmap
-   Skill gap suggestions

------------------------------------------------------------------------

## Learning Agent

Tasks

-   Learning roadmap
-   Weekly study plan
-   Resource suggestions

------------------------------------------------------------------------

## Productivity Agent

Tasks

-   Prioritize tasks
-   Generate daily plan
-   Time-block schedule

------------------------------------------------------------------------

## Finance Agent

Tasks

-   Budget planner
-   Savings estimate
-   Bill reminders

------------------------------------------------------------------------

## Document Agent

Tasks

-   Read PDF
-   Extract information
-   Generate summary
-   Produce action items

------------------------------------------------------------------------

# Sprint 4 -- MCP Tool Layer

## PDF Tool

Checklist

-   Upload
-   Parse
-   Extract text
-   Return structured output

------------------------------------------------------------------------

## Calculator Tool

Checklist

-   Arithmetic
-   Budget calculations
-   Percentage calculations

------------------------------------------------------------------------

## Memory Tool

Checklist

-   Save
-   Read
-   Update
-   Delete

------------------------------------------------------------------------

## Notes Tool

Checklist

-   Temporary notes
-   Session context

------------------------------------------------------------------------

## File Tool

Checklist

-   Upload
-   Read
-   Delete

------------------------------------------------------------------------

# Sprint 5 -- Memory Layer

## Session Memory

-   Current conversation
-   Uploaded files
-   Active tasks

## Persistent Memory

-   User preferences
-   Learning goals
-   Budget preferences

Validation

-   Ask user permission before saving.

------------------------------------------------------------------------

# Sprint 6 -- User Interface

## Streamlit Pages

### Home

-   Project overview
-   Quick start

### Chat

-   Conversation
-   Agent responses
-   File upload

### Sidebar

-   Active agents
-   Session details
-   Settings

------------------------------------------------------------------------

# Sprint 7 -- Testing

## Unit Testing

-   Coordinator
-   Every specialist agent
-   Every tool
-   Memory layer

## Integration Testing

-   Multi-agent routing
-   PDF workflow
-   Mixed requests

## Manual Testing

Scenario 1

"I have an interview next week."

Scenario 2

"Plan my monthly budget."

Scenario 3

Upload resume.

Scenario 4

Mixed career + productivity query.

------------------------------------------------------------------------

# Sprint 8 -- Submission Assets

## GitHub

-   Clean repository
-   README
-   Screenshots
-   Architecture diagrams

## Kaggle

-   Write-up
-   Cover image
-   Media gallery

## Video

Maximum 5 minutes

Include:

-   Problem
-   Solution
-   Architecture
-   Demo
-   Closing

------------------------------------------------------------------------

# Definition of Done

The project is complete when:

-   Coordinator Agent works.
-   Specialist agents respond correctly.
-   Tools are integrated.
-   Memory behaves as expected.
-   Streamlit UI is functional.
-   Documentation is complete.
-   README is polished.
-   Demo video is recorded.
-   Kaggle submission is ready.

------------------------------------------------------------------------

# Daily Execution Checklist

## Day 1

☐ Setup project

☐ Connect Gemini

☐ Build Coordinator Agent

☐ Implement Career Agent

☐ Implement Learning Agent

☐ Build basic Streamlit interface

------------------------------------------------------------------------

## Day 2

☐ Finish remaining agents

☐ Integrate MCP tools

☐ Add memory

☐ Test application

☐ Capture screenshots

☐ Record demo

☐ Finalize README

☐ Submit to Kaggle

------------------------------------------------------------------------

# Risk Management

  Risk               Mitigation
  ------------------ ----------------------------------------
  API issues         Mock responses for testing
  Time constraints   Focus on MVP only
  UI delays          Keep Streamlit interface simple
  Feature creep      Do not add new features after Sprint 4

------------------------------------------------------------------------

# Final Goal

Deliver a clean, modular, privacy-focused multi-agent AI concierge that
demonstrates agent orchestration, tool usage, and thoughtful engineering
rather than a simple chatbot.
