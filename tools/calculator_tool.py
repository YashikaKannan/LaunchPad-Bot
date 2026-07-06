"""
Calculator Tool for LaunchPad Bot.
Safely evaluates basic mathematical expressions without executing arbitrary code.
"""

import re
from typing import Any, Dict

from tools.tracking import register_tool_usage
from utils.logger import logger

# Regex to whitelist safe math expression characters: digits, simple operations, brackets, spaces
SAFE_MATH_REGEX = re.compile(r"^[0-9+\-*/%().\s]+$")

def execute(input_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Executes a calculation on a mathematical expression.
    
    Args:
        input_data (Dict[str, Any]): Must contain "expression".
        
    Returns:
        Dict[str, Any]: Standardized JSON response.
    """
    logger.info(f"Executing Calculator Tool with input: {input_data}")
    register_tool_usage("Calculator Tool")
    
    # 1. Validation
    if not isinstance(input_data, dict):
        return {
            "status": "error",
            "result": "",
            "error": "Input data must be a dictionary."
        }
        
    expression = input_data.get("expression")
    if expression is None:
        return {
            "status": "error",
            "result": "",
            "error": "Missing required parameter 'expression'."
        }
        
    expr_str = str(expression).strip()
    if not expr_str:
        return {
            "status": "error",
            "result": "",
            "error": "Expression parameter is empty."
        }
        
    if not SAFE_MATH_REGEX.match(expr_str):
        return {
            "status": "error",
            "result": "",
            "error": "Invalid character in expression. Only numbers and basic operators (+, -, *, /, %, parenthesis) are allowed."
        }
        
    # 2. Evaluation
    try:
        # Use eval only after strict regex whitelisting
        # Provide empty global and local dicts to isolate context
        result = eval(expr_str, {"__builtins__": None}, {})
        logger.info(f"Calculator Tool output: {result}")
        return {
            "status": "success",
            "result": str(result),
            "error": None
        }
    except ZeroDivisionError:
        error_msg = "Calculation failed: Division by zero."
        logger.error(error_msg)
        return {
            "status": "error",
            "result": "",
            "error": error_msg
        }
    except Exception as e:
        error_msg = f"Failed to evaluate expression: {e}"
        logger.error(error_msg)
        return {
            "status": "error",
            "result": "",
            "error": error_msg
        }
