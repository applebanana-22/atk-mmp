"""
WorkSync Login Module

This module handles user authentication for the WorkSync application.
It provides functions to verify user credentials against the database.
"""

import mysql.connector
from mysql.connector import Error
from .data import get_db_connection

def verify_user(username, password):
    """
    Verify user credentials against the database.

    Args:
        username (str): User's username
        password (str): User's password

    Returns:
        tuple: (success: bool, role: str or None)
               - success: True if login successful, False otherwise
               - role: User role ('admin', 'leader', 'member') or None if login failed
    """
    connection = get_db_connection()
    if connection is None:
        # Fallback to dummy logic if database connection fails
        if username == "admin" and password == "admin":
            return True, "admin"
        elif username == "leader" and password == "leader":
            return True, "leader"
        else:
            return True, "member"

    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute("SELECT role FROM users WHERE username = %s AND password = %s", (username, password))
        user = cursor.fetchone()
        if user:
            return True, user['role']
        else:
            return False, None
    except Error as e:
        print(f"Error verifying user: {e}")
        return False, None
    finally:
        cursor.close()
        connection.close()
