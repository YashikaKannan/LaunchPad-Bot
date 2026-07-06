"""
Session Memory layer for LaunchPad Bot.
Manages transient context and session notes in-memory.
"""

import threading
from typing import Dict, List, Any, Optional
from utils.logger import logger

# Thread lock for thread-safe session memory modifications
_session_lock = threading.Lock()

# Global session dictionary storing notes, file cache, and temporary variables
_session_data: Dict[str, Any] = {
    "notes": [],
    "files": {},
    "variables": {}
}

def add_note(note: str) -> str:
    """
    Appends a transient note to the active session.
    
    Args:
        note (str): Content of the note.
        
    Returns:
        str: Success confirmation message.
    """
    with _session_lock:
        _session_data["notes"].append(note)
        logger.debug(f"Added note to session. Total notes: {len(_session_data['notes'])}")
    return "Note added successfully."

def get_notes() -> List[str]:
    """
    Retrieves all transient notes stored in the current session.
    
    Returns:
        List[str]: List of stored notes.
    """
    with _session_lock:
        return list(_session_data["notes"])

def clear_notes() -> None:
    """
    Clears all session-specific notes.
    """
    with _session_lock:
        _session_data["notes"].clear()
        logger.debug("Cleared session notes.")

def cache_file(file_name: str, content: str) -> None:
    """
    Caches an uploaded file's content in-memory for the current session.
    
    Args:
        file_name (str): The filename identifier.
        content (str): Extracted file content string.
    """
    with _session_lock:
        _session_data["files"][file_name] = content
        logger.debug(f"Cached file '{file_name}' in session memory.")

def get_cached_file(file_name: str) -> Optional[str]:
    """
    Retrieves cached file contents.
    
    Args:
        file_name (str): Filename identifier.
        
    Returns:
        Optional[str]: Cached text content, or None if not found.
    """
    with _session_lock:
        return _session_data["files"].get(file_name)

def delete_cached_file(file_name: str) -> bool:
    """
    Removes a cached file from session memory.
    
    Args:
        file_name (str): Filename to delete.
        
    Returns:
        bool: True if deleted, False if not found.
    """
    with _session_lock:
        if file_name in _session_data["files"]:
            del _session_data["files"][file_name]
            logger.debug(f"Removed file '{file_name}' from session cache.")
            return True
    return False

def list_cached_files() -> List[str]:
    """
    Lists names of all files currently cached in the session.
    
    Returns:
        List[str]: List of filenames.
    """
    with _session_lock:
        return list(_session_data["files"].keys())

def set_variable(name: str, value: Any) -> None:
    """
    Sets a session-scoped variable.
    
    Args:
        name (str): Key identifier.
        value (Any): Value.
    """
    with _session_lock:
        _session_data["variables"][name] = value

def get_variable(name: str, default: Any = None) -> Any:
    """
    Gets a session-scoped variable.
    
    Args:
        name (str): Key identifier.
        default (Any): Default value if not found.
        
    Returns:
        Any: Cached variable value.
    """
    with _session_lock:
        return _session_data["variables"].get(name, default)

def clear_session() -> None:
    """
    Wipes all transient session memory parameters.
    """
    with _session_lock:
        _session_data["notes"].clear()
        _session_data["files"].clear()
        _session_data["variables"].clear()
        logger.info("Cleared all session memory caches.")
