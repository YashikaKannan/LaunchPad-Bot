"""
Persistent Memory layer for LaunchPad Bot.
Enforces security settings by validating user consent before reading/writing database entries.
"""

from typing import Optional
from memory.storage import execute_read, execute_query, initialize_db
from utils.logger import logger

class ConsentRequiredError(Exception):
    """Exception raised when database access is attempted without user consent."""
    pass

def set_consent(consented: bool) -> None:
    """
    Updates the user's data consent preference.
    If consent is revoked (False), all persistent key-value records are purged for privacy.
    
    Args:
        consented (bool): True if user gives permission to store data, False otherwise.
    """
    val = 1 if consented else 0
    execute_query("UPDATE user_consent SET consented = ? WHERE id = 1", (val,))
    logger.info(f"User storage consent updated to: {consented}")
    
    if not consented:
        logger.info("Consent revoked. Purging persistent data tables...")
        clear_persistent_data()

def has_consent() -> bool:
    """
    Checks if the user has given consent to store persistent information.
    
    Returns:
        bool: True if consent is active, False otherwise.
    """
    try:
        result = execute_read("SELECT consented FROM user_consent WHERE id = 1")
        if result and result[0][0] == 1:
            return True
    except Exception as e:
        logger.error(f"Error checking storage consent: {e}")
    return False

def save_data(key: str, value: str) -> bool:
    """
    Saves a key-value pair to persistent memory if consent is active.
    
    Args:
        key (str): Lookup identifier.
        value (str): Value string (can be stringified JSON).
        
    Returns:
        bool: True if save succeeded.
        
    Raises:
        ConsentRequiredError: If user consent has not been granted.
    """
    if not has_consent():
        raise ConsentRequiredError("Persistent memory access denied. User consent is required.")
        
    execute_query(
        "INSERT OR REPLACE INTO persistent_memory (key, value) VALUES (?, ?)",
        (key, value)
    )
    logger.debug(f"Saved key '{key}' to database.")
    return True

def get_data(key: str) -> Optional[str]:
    """
    Retrieves value for key from persistent memory if consent is active.
    
    Args:
        key (str): Lookup identifier.
        
    Returns:
        Optional[str]: The string value if found, else None.
        
    Raises:
        ConsentRequiredError: If user consent has not been granted.
    """
    if not has_consent():
        raise ConsentRequiredError("Persistent memory access denied. User consent is required.")
        
    rows = execute_read("SELECT value FROM persistent_memory WHERE key = ?", (key,))
    if rows:
        return str(rows[0][0])
    return None

def delete_data(key: str) -> bool:
    """
    Deletes a key-value record from persistent memory if consent is active.
    
    Args:
        key (str): Lookup identifier.
        
    Returns:
        bool: True if deletion succeeded.
        
    Raises:
        ConsentRequiredError: If user consent has not been granted.
    """
    if not has_consent():
        raise ConsentRequiredError("Persistent memory access denied. User consent is required.")
        
    execute_query("DELETE FROM persistent_memory WHERE key = ?", (key,))
    logger.debug(f"Deleted key '{key}' from database.")
    return True

def clear_persistent_data() -> None:
    """
    Wipes all key-value entries in persistent_memory.
    """
    execute_query("DELETE FROM persistent_memory")
    logger.info("Purged all persistent key-value records.")

def clear_all() -> None:
    """
    Wipes both user settings and resets consent flag to False.
    """
    clear_persistent_data()
    set_consent(False)
    logger.info("Reset user consent flag and wiped database.")
