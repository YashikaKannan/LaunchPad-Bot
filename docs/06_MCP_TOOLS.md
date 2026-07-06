# 06_MCP_TOOLS.md

# LaunchPad Bot -- MCP Tools Design

> Project: LaunchPad Bot\
> Purpose: Define every tool available to the AI agents and how they are
> used.

------------------------------------------------------------------------

# 1. Why MCP Tools?

Instead of asking the language model to guess or perform every task
itself, LaunchPad Bot provides tools that agents can invoke to perform
reliable operations such as reading PDFs, storing notes, calculating
budgets, and managing files.

Benefits: - Better accuracy - Reduced hallucinations - Reusable
functionality - Easier maintenance - Clear separation between reasoning
and execution

------------------------------------------------------------------------

# 2. Tool Architecture

``` text
                Coordinator Agent
                       │
        ┌──────────────┼──────────────┐
        ▼              ▼              ▼
   Specialist Agents  ...        Specialist Agents
                       │
                 MCP Tool Layer
   ┌────────┬────────┬────────┬────────┬────────┐
   ▼        ▼        ▼        ▼        ▼
 PDF Tool Memory  Calculator Notes  File Tool
```

------------------------------------------------------------------------

# 3. PDF Tool

## Purpose

Extract text from uploaded PDF documents.

## Supported Files

-   Resume
-   Offer Letter
-   Interview Email
-   Bills
-   Certificates
-   Study Notes

## Input

-   PDF file

## Output

-   Extracted text
-   Page count
-   Basic metadata

## Used By

-   Document Agent
-   Career Agent

------------------------------------------------------------------------

# 4. Calculator Tool

## Purpose

Perform deterministic calculations.

## Supported Operations

-   Addition
-   Subtraction
-   Multiplication
-   Division
-   Percentage
-   Savings estimate
-   Budget calculations

## Used By

-   Finance Agent

------------------------------------------------------------------------

# 5. Memory Tool

## Purpose

Store and retrieve user-approved information.

## Operations

-   Save
-   Read
-   Update
-   Delete

## Stores

-   Learning goals
-   Career goals
-   Budget preferences
-   User settings

## Used By

-   Coordinator Agent
-   Career Agent
-   Learning Agent
-   Productivity Agent
-   Finance Agent

------------------------------------------------------------------------

# 6. Notes Tool

## Purpose

Maintain temporary notes during the current session.

## Example

User: "Remind me to revise DSA after work."

The note is stored for the session and can be reused while planning.

## Used By

-   Learning Agent
-   Productivity Agent

------------------------------------------------------------------------

# 7. File Tool

## Purpose

Manage uploaded files.

## Operations

-   Upload
-   Read
-   Delete
-   Retrieve

## Supported Types

-   PDF
-   TXT
-   DOCX (future)

## Used By

-   Document Agent
-   Coordinator Agent

------------------------------------------------------------------------

# 8. Tool Invocation Flow

Example Request

"I uploaded my resume. Help me prepare for my interview."

Workflow

1.  Coordinator receives request.
2.  Document Agent calls PDF Tool.
3.  PDF Tool extracts text.
4.  Career Agent reviews resume.
5.  Learning Agent creates roadmap.
6.  Coordinator combines responses.

------------------------------------------------------------------------

# 9. Error Handling

PDF Tool - Corrupted file - Empty document - Unsupported format

Calculator Tool - Invalid expression - Divide by zero

Memory Tool - Missing key - Permission denied

File Tool - File not found - Unsupported extension

Every tool should return: - Status - Result - Error message (if
applicable)

------------------------------------------------------------------------

# 10. Security

-   Never store data without user consent.
-   Validate uploaded files.
-   Store API keys in environment variables.
-   Avoid logging sensitive information.
-   Allow users to clear stored data.

------------------------------------------------------------------------

# 11. Future MCP Tools

-   Calendar Tool
-   Email Tool
-   Web Search Tool
-   Notification Tool
-   Weather Tool
-   OCR Tool
-   Voice Tool

------------------------------------------------------------------------

# 12. Tool Interface (Concept)

Every tool should expose:

``` python
execute(input_data) -> {
    "status": "...",
    "result": "...",
    "error": None
}
```

This keeps all tools consistent and easy for agents to use.

------------------------------------------------------------------------

# 13. Summary

The MCP Tool Layer extends LaunchPad Bot beyond simple text generation.
Agents rely on specialized tools to interact with documents, perform
calculations, manage files, and remember user-approved information,
resulting in a more reliable and practical AI concierge.
