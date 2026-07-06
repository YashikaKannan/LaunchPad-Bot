# 05_AGENT_DESIGN.md


# 1. Agent Architecture

``` text
                    User
                      │
                      ▼
             Coordinator Agent
                      │
 ┌──────────┬──────────┬──────────┬──────────┬──────────┐
 ▼          ▼          ▼          ▼          ▼
Career   Learning Productivity Finance  Document
 Agent      Agent      Agent      Agent     Agent
                      │
                      ▼
                 MCP Tool Layer
```

------------------------------------------------------------------------

# 2. Coordinator Agent

## Purpose

Acts as the brain of the application.

## Responsibilities

-   Understand user intent.
-   Route requests.
-   Invoke one or more specialist agents.
-   Merge results.
-   Return one final response.

## Example Routing

  User Request              Agents
  ------------------------- ----------------------------------
  Interview preparation     Career + Learning
  Plan my day               Productivity
  Budget planning           Finance
  Summarize my resume       Document
  Resume + interview prep   Document + Career + Productivity

## Tools

-   Memory Tool
-   File Tool

------------------------------------------------------------------------

# 3. Career Agent

## Goal

Support career growth.

### Responsibilities

-   Resume review
-   Skill-gap analysis
-   Interview preparation
-   Career roadmap
-   Certification suggestions

### Inputs

-   User prompt
-   Resume
-   Preferred role

### Outputs

-   Resume feedback
-   Interview checklist
-   Career action plan

### Tools

-   PDF Tool
-   Memory Tool

### Prompt

"You are an experienced career mentor. Provide practical, structured and
actionable advice."

------------------------------------------------------------------------

# 4. Learning Agent

## Goal

Create personalized learning plans.

### Responsibilities

-   Roadmaps
-   Weekly plans
-   Resource suggestions
-   Progress guidance

### Inputs

-   Skill
-   Time available

### Outputs

-   Learning roadmap
-   Weekly milestones

### Tools

-   Notes Tool
-   Memory Tool

------------------------------------------------------------------------

# 5. Productivity Agent

## Goal

Improve organization and planning.

### Responsibilities

-   Prioritize tasks
-   Build schedules
-   Create checklists
-   Suggest focus sessions

### Inputs

-   Tasks
-   Deadlines

### Outputs

-   Daily planner
-   Prioritized tasks

### Tools

-   Notes Tool
-   Memory Tool

------------------------------------------------------------------------

# 6. Finance Agent

## Goal

Assist with personal finance.

### Responsibilities

-   Budget planning
-   Savings advice
-   Bill reminders
-   Expense summaries

### Inputs

-   Income
-   Expenses

### Outputs

-   Budget report
-   Savings suggestions

### Tools

-   Calculator Tool
-   Memory Tool

------------------------------------------------------------------------

# 7. Document Agent

## Goal

Understand uploaded documents.

### Supported Files

-   Resume
-   Offer letter
-   Interview email
-   Bills
-   Certificates

### Responsibilities

-   Extract text
-   Summarize
-   Detect action items
-   Share information with other agents

### Tools

-   PDF Tool
-   File Tool

------------------------------------------------------------------------

# 8. Collaboration Workflow

Example:

User: 'I have a CTS interview in three weeks. Here is my resume.'

Flow:

1.  Coordinator receives request.
2.  Document Agent extracts resume details.
3.  Career Agent analyzes resume.
4.  Learning Agent creates study roadmap.
5.  Productivity Agent prepares schedule.
6.  Coordinator combines responses.

------------------------------------------------------------------------

# 9. Standard Agent Response

``` text
Agent:
Task:
Findings:
Recommendations:
Confidence:
```

------------------------------------------------------------------------

# 10. Error Handling

Handle: - Empty prompts - Invalid PDF - Unsupported file types - Tool
failures - Model timeout

Return friendly guidance instead of technical errors.

------------------------------------------------------------------------

# 11. Future Agents

-   Wellness Agent
-   Calendar Agent
-   Email Agent
-   Travel Agent
-   Notification Agent

------------------------------------------------------------------------

# 12. Summary

LaunchPad Bot uses a Coordinator Agent to orchestrate specialist AI
agents. This modular design improves maintainability, explainability,
scalability, and aligns with modern AI agent engineering principles.
