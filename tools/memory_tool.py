"""
Memory Tool for LaunchPad Bot.
Interfaces with persistent SQLite memory, respecting user privacy consent configurations.
"""

from typing import Any, Dict

from memory import persistent_memory
from tools.tracking import register_tool_usage
from utils.logger import logger

def execute(input_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Executes memory read, write, or consent update actions.
    
    Args:
        input_data (Dict[str, Any]): Must contain "action", and conditional parameters
                                     "key", "value", or "consent_val".
                                     
    Returns:
        Dict[str, Any]: Standardized JSON response.
    """
    logger.info(f"Executing Memory Tool with input: {input_data}")
    register_tool_usage("Memory Tool")
    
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
        if action_str == "has_consent":
            consent_active = persistent_memory.has_consent()
            return {
                "status": "success",
                "result": str(consent_active),
                "error": None
            }
            
        elif action_str == "set_consent":
            consent_val = input_data.get("consent_val")
            if consent_val is None:
                return {
                    "status": "error",
                    "result": "",
                    "error": "Missing parameter 'consent_val' for set_consent action."
                }
            # Convert to boolean
            bool_consent = bool(consent_val)
            persistent_memory.set_consent(bool_consent)
            return {
                "status": "success",
                "result": f"Consent successfully updated to: {bool_consent}",
                "error": None
            }
            
        elif action_str == "save":
            key = input_data.get("key")
            value = input_data.get("value")
            if not key or value is None:
                return {
                    "status": "error",
                    "result": "",
                    "error": "Missing required parameter 'key' or 'value' for save action."
                }
            persistent_memory.save_data(str(key), str(value))
            return {
                "status": "success",
                "result": f"Successfully saved key '{key}'",
                "error": None
            }
            
        elif action_str == "retrieve":
            key = input_data.get("key")
            if not key:
                return {
                    "status": "error",
                    "result": "",
                    "error": "Missing required parameter 'key' for retrieve action."
                }
            val = persistent_memory.get_data(str(key))
            return {
                "status": "success",
                "result": val if val is not None else "",
                "error": None
            }
            
        elif action_str == "delete":
            key = input_data.get("key")
            if not key:
                return {
                    "status": "error",
                    "result": "",
                    "error": "Missing required parameter 'key' for delete action."
                }
            persistent_memory.delete_data(str(key))
            return {
                "status": "success",
                "result": f"Successfully deleted key '{key}'",
                "error": None
            }
            
        else:
            return {
                "status": "error",
                "result": "",
                "error": f"Unsupported action: '{action_str}'"
            }
            
    except persistent_memory.ConsentRequiredError as cre:
        logger.warning(f"Memory access blocked: {cre}")
        return {
            "status": "error",
            "result": "",
            "error": "ConsentRequired: User consent has not been granted for database persistence."
        }
    except Exception as e:
        error_msg = f"Memory tool execution failed: {e}"
        logger.error(error_msg)
        return {
            "status": "error",
            "result": "",
            "error": error_msg
        }
