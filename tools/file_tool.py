"""
File Tool for LaunchPad Bot.
Manages file operations in the local workspace directory under 'uploads/'.
"""

import os
from typing import Any, Dict

from memory import session_memory
from tools.tracking import register_tool_usage
from utils.logger import logger

# Establish absolute uploads folder in workspace
UPLOADS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "uploads"
)

def execute(input_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Executes file save, read, deletion, or listings.
    
    Args:
        input_data (Dict[str, Any]): Must contain "action", and conditional parameters
                                     "file_name", "content" (string).
                                     
    Returns:
        Dict[str, Any]: Standardized JSON response.
    """
    logger.info(f"Executing File Tool with input: {input_data}")
    register_tool_usage("File Tool")
    
    if not isinstance(input_data, dict):
        return {
            "status": "error",
            "result": "",
            "error": "Input data must be a dictionary."
        }
        
    action = input_data.get("action")
    if not action:
        return {
            "status": "error",
            "result": "",
            "error": "Missing required parameter 'action'."
        }
        
    action_str = str(action).lower().strip()
    os.makedirs(UPLOADS_DIR, exist_ok=True)
    
    try:
        if action_str == "save":
            file_name = input_data.get("file_name")
            content = input_data.get("content")
            
            if not file_name or content is None:
                return {
                    "status": "error",
                    "result": "",
                    "error": "Missing required parameters 'file_name' or 'content' for save action."
                }
                
            file_path = os.path.join(UPLOADS_DIR, str(file_name))
            
            # Write content (support writing strings, or standard bytes if passed)
            if isinstance(content, bytes):
                with open(file_path, "wb") as f:
                    f.write(content)
            else:
                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(str(content))
                    
            # Cache the path in session memory for convenience
            session_memory.cache_file(str(file_name), file_path)
            
            logger.info(f"Successfully saved uploaded file: {file_path}")
            return {
                "status": "success",
                "result": file_path,  # Return local path to allow PDF Tool to load it directly
                "error": None
            }
            
        elif action_str == "read":
            file_name = input_data.get("file_name")
            if not file_name:
                return {
                    "status": "error",
                    "result": "",
                    "error": "Missing required parameter 'file_name' for read action."
                }
                
            file_path = os.path.join(UPLOADS_DIR, str(file_name))
            if not os.path.exists(file_path):
                return {
                    "status": "error",
                    "result": "",
                    "error": f"File '{file_name}' not found."
                }
                
            # If it's a PDF, direct the agent to use PDF Tool instead
            if file_name.lower().endswith(".pdf"):
                return {
                    "status": "success",
                    "result": f"[PDF File: Path={file_path}. Use PDF Tool to parse text content.]",
                    "error": None
                }
                
            with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                text_content = f.read()
                
            return {
                "status": "success",
                "result": text_content,
                "error": None
            }
            
        elif action_str == "delete":
            file_name = input_data.get("file_name")
            if not file_name:
                return {
                    "status": "error",
                    "result": "",
                    "error": "Missing required parameter 'file_name' for delete action."
                }
                
            file_path = os.path.join(UPLOADS_DIR, str(file_name))
            if os.path.exists(file_path):
                os.remove(file_path)
                
            # Remove from session memory cache
            session_memory.delete_cached_file(str(file_name))
            
            logger.info(f"Deleted file '{file_name}' from uploads directory.")
            return {
                "status": "success",
                "result": f"Successfully deleted file '{file_name}'",
                "error": None
            }
            
        elif action_str == "list":
            files = os.listdir(UPLOADS_DIR)
            files_str = "\n".join(f"- {f}" for f in files) if files else "No files uploaded."
            return {
                "status": "success",
                "result": files_str,
                "error": None
            }
            
        else:
            return {
                "status": "error",
                "result": "",
                "error": f"Unsupported action: '{action_str}'"
            }
            
    except Exception as e:
        error_msg = f"File tool execution failed: {e}"
        logger.error(error_msg)
        return {
            "status": "error",
            "result": "",
            "error": error_msg
        }
