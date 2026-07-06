"""
Notes Tool for LaunchPad Bot.
Interfaces with session memory to store and manage transient notes.
"""

from typing import Any, Dict

from memory import session_memory
from tools.tracking import register_tool_usage
from utils.logger import logger

def execute(input_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Executes session notes operations.
    
    Args:
        input_data (Dict[str, Any]): Must contain "action", and conditional parameter "note".
        
    Returns:
        Dict[str, Any]: Standardized JSON response.
    """
    logger.info(f"Executing Notes Tool with input: {input_data}")
    register_tool_usage("Notes Tool")
    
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
    
    try:
        if action_str == "add":
            note = input_data.get("note")
            if note is None:
                return {
                    "status": "error",
                    "result": "",
                    "error": "Missing required parameter 'note' for add action."
                }
            msg = session_memory.add_note(str(note))
            return {
                "status": "success",
                "result": msg,
                "error": None
            }
            
        elif action_str == "get":
            notes = session_memory.get_notes()
            # Return list of notes as a stringified list or comma separated values
            notes_str = "\n".join(f"- {note}" for note in notes) if notes else "No notes stored."
            return {
                "status": "success",
                "result": notes_str,
                "error": None
            }
            
        elif action_str == "clear":
            session_memory.clear_notes()
            return {
                "status": "success",
                "result": "Cleared all session notes successfully.",
                "error": None
            }
            
        else:
            return {
                "status": "error",
                "result": "",
                "error": f"Unsupported action: '{action_str}'"
            }
            
    except Exception as e:
        error_msg = f"Notes tool execution failed: {e}"
        logger.error(error_msg)
        return {
            "status": "error",
            "result": "",
            "error": error_msg
        }
