"""
SQLite Database interface for LaunchPad Bot.
Initializes the database schema and provides basic execution helpers.
"""

import os
import sqlite3
from typing import Any, List, Tuple, Optional
from utils.logger import logger

DB_FILE = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "launchpad_bot.db"
)

def get_connection() -> sqlite3.Connection:
    """
    Establishes and returns a database connection.
    
    Returns:
        sqlite3.Connection: SQLite connection object.
    """
    return sqlite3.connect(DB_FILE)

def initialize_db() -> None:
    """
    Initializes the SQLite database schemas if they do not exist.
    Creates tables for consent check and general key-value persistent memory.
    """
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            
            # Consent table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS user_consent (
                    id INTEGER PRIMARY KEY CHECK (id = 1),
                    consented INTEGER NOT NULL DEFAULT 0
                )
            """)
            
            # Insert default consent row if it doesn't exist
            cursor.execute("INSERT OR IGNORE INTO user_consent (id, consented) VALUES (1, 0)")
            
            # Persistent memory key-value store
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS persistent_memory (
                    key TEXT PRIMARY KEY,
                    value TEXT NOT NULL
                )
            """)
            
            conn.commit()
            logger.info("SQLite database initialized successfully.")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")
        raise e

def execute_query(query: str, params: Tuple[Any, ...] = ()) -> None:
    """
    Executes a write query (INSERT, UPDATE, DELETE).
    
    Args:
        query (str): SQL statement to run.
        params (Tuple[Any, ...]): SQL bind variables.
    """
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            conn.commit()
    except Exception as e:
        logger.error(f"Error executing write query '{query}': {e}")
        raise e

def execute_read(query: str, params: Tuple[Any, ...] = ()) -> List[Tuple[Any, ...]]:
    """
    Executes a read query (SELECT).
    
    Args:
        query (str): SQL query.
        params (Tuple[Any, ...]): SQL bind variables.
        
    Returns:
        List[Tuple[Any, ...]]: Result set.
    """
    try:
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, params)
            return cursor.fetchall()
    except Exception as e:
        logger.error(f"Error executing read query '{query}': {e}")
        raise e
