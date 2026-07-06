"""
PDF Text Extraction Tool for LaunchPad Bot.
Parses local PDF files and returns clean extracted text.
"""

import os
from typing import Any, Dict

from pypdf import PdfReader

from tools.tracking import register_tool_usage
from utils.logger import logger

def execute(input_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Executes the PDF text extraction.
    
    Args:
        input_data (Dict[str, Any]): Must contain "file_path".
        
    Returns:
        Dict[str, Any]: Standardized JSON response.
    """
    logger.info(f"Executing PDF Tool with input: {input_data}")
    register_tool_usage("PDF Tool")
    
    # 1. Validation
    if not isinstance(input_data, dict):
        return {
            "status": "error",
            "result": "",
            "error": "Input data must be a dictionary."
        }
        
    file_path = input_data.get("file_path")
    if not file_path:
        return {
            "status": "error",
            "result": "",
            "error": "Missing required parameter 'file_path'."
        }
        
    if not os.path.exists(file_path):
        return {
            "status": "error",
            "result": "",
            "error": f"File not found at: {file_path}"
        }
        
    if not file_path.lower().endswith(".pdf"):
        return {
            "status": "error",
            "result": "",
            "error": "Provided file is not a PDF."
        }
        
    # 2. Extraction
    try:
        reader = PdfReader(file_path)
        extracted_text = []
        for i, page in enumerate(reader.pages):
            text = page.extract_text()
            if text:
                extracted_text.append(text)
                
        full_text = "\n".join(extracted_text)
        
        logger.info(f"PDF Tool successfully extracted {len(full_text)} characters from {len(reader.pages)} pages.")
        return {
            "status": "success",
            "result": full_text,
            "error": None
        }
    except Exception as e:
        error_msg = f"Failed to parse PDF: {e}"
        logger.error(error_msg)
        return {
            "status": "error",
            "result": "",
            "error": error_msg
        }
