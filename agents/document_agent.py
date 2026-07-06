"""
Document Agent for LaunchPad Bot.
Responsible for parsing PDFs and extracting structured data.
"""

import os
from typing import Optional

from agents.base_agent import BaseAgent
from ai.prompts import DOCUMENT_AGENT_SYSTEM_PROMPT
from tools import file_tool, pdf_tool
from utils.logger import logger

class DocumentAgent(BaseAgent):
    """Agent that analyzes uploaded files (PDFs/Text) and generates summaries/action items."""
    
    def __init__(self) -> None:
        super().__init__(
            name="Document Agent",
            system_prompt=DOCUMENT_AGENT_SYSTEM_PROMPT
        )

    def process_document(self, file_path: str, user_prompt: Optional[str] = None) -> str:
        """
        Parses a document using PDF/File tools and runs analysis.
        
        Args:
            file_path (str): Path to the uploaded document.
            user_prompt (Optional[str]): Optional user query related to the document.
            
        Returns:
            str: Agent's findings and recommendations.
        """
        logger.info(f"Document Agent processing file: {file_path}")
        
        # 1. Check extension and run appropriate tool
        if file_path.lower().endswith(".pdf"):
            tool_result = pdf_tool.execute({"file_path": file_path})
        else:
            # Try reading as general text using File Tool
            file_name = os.path.basename(file_path)
            tool_result = file_tool.execute({"action": "read", "file_name": file_name})
            
        if tool_result.get("status") == "error":
            logger.error(f"Document Agent tool execution failed: {tool_result.get('error')}")
            return self.run(
                prompt=f"Please analyze this document. (Note: Extraction failed: {tool_result.get('error')})",
                context=f"File: {file_path}"
            )
            
        document_text = tool_result.get("result", "")
        
        # Truncate text if it is excessively long to protect token limits
        if len(document_text) > 20000:
            document_text = document_text[:20000] + "\n... [TRUNCATED DUE TO SIZE] ..."
            
        # 2. Run analysis
        prompt = user_prompt or "Analyze this document, extract key entities, summarize contents, and detect action items."
        return self.run(prompt=prompt, context=document_text)
