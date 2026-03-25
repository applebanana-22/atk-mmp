"""
WorkSync Database Module

This module handles all database operations for the WorkSync application.
It provides functions to connect to MySQL database, create tables, and perform
CRUD operations on tasks, members, and activity logs.

Database Schema:
- tasks: Stores project tasks with assignments and timelines
- members: Stores team member information
- activity_log: Records system activities and user actions
- users: Stores user authentication information
"""

from datetime import datetime
import mysql.connector
from mysql.connector import Error

# Database configuration - Update these with your MySQL details
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'root',
    'database': 'work_sync'
}

def get_db_connection():
    """
    Establish and return a connection to the MySQL database.

    Returns:
        mysql.connector.connection.MySQLConnection or None: Database connection object if successful, None if failed
    """
    try:
        connection = mysql.connector.connect(**DB_CONFIG)
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def create_tables():
    """
    Create all necessary database tables if they don't exist.
    This function is called automatically when the module is imported.
    """
    connection = get_db_connection()
    if connection is None:
        return
    cursor = connection.cursor()
    try:
        # Create tasks table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                description TEXT,
                start_date DATE,
                duration INT,
                end_date DATE,
                assigned_to VARCHAR(255),
                created_by VARCHAR(255)
            )
        """)

        # Create members table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS members (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(255) UNIQUE NOT NULL
            )
        """)

        # Create activity_log table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS activity_log (
                id INT AUTO_INCREMENT PRIMARY KEY,
                message TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Create users table for login
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                username VARCHAR(255) UNIQUE NOT NULL,
                password VARCHAR(255) NOT NULL,
                role VARCHAR(50) NOT NULL
            )
        """)

        connection.commit()
        print("Tables created successfully")
    except Error as e:
        print(f"Error creating tables: {e}")
    finally:
        cursor.close()
        connection.close()

# Initialize database on import
create_tables()

def get_tasks():
    """
    Retrieve all tasks from the database.

    Returns:
        list: List of task dictionaries with keys: id, title, description,
              start_date, duration, end_date, assigned_to, created_by
    """
    connection = get_db_connection()
    if connection is None:
        return []
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM tasks ORDER BY id")
        tasks = cursor.fetchall()
        return tasks
    except Error as e:
        print(f"Error fetching tasks: {e}")
        return []
    finally:
        cursor.close()
        connection.close()

def add_task(title, description, start_date, duration, end_date, assigned_to, created_by):
    """
    Add a new task to the database.

    Args:
        title (str): Task title
        description (str): Task description
        start_date (str): Start date in YYYY-MM-DD format
        duration (int): Task duration in days
        end_date (str): End date in YYYY-MM-DD format
        assigned_to (str): Name of assigned member
        created_by (str): Name of user who created the task

    Returns:
        bool: True if task was added successfully, False otherwise
    """
    connection = get_db_connection()
    if connection is None:
        return False
    cursor = connection.cursor()
    try:
        cursor.execute("""
            INSERT INTO tasks (title, description, start_date, duration, end_date, assigned_to, created_by)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (title, description, start_date, duration, end_date, assigned_to, created_by))
        connection.commit()
        return True
    except Error as e:
        print(f"Error adding task: {e}")
        return False
    finally:
        cursor.close()
        connection.close()

def get_members():
    """
    Retrieve all member names from the database.

    Returns:
        list: List of member names as strings
    """
    connection = get_db_connection()
    if connection is None:
        return []
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute("SELECT name FROM members ORDER BY name")
        members = cursor.fetchall()
        return [member['name'] for member in members]
    except Error as e:
        print(f"Error fetching members: {e}")
        return []
    finally:
        cursor.close()
        connection.close()

def add_member(name):
    """
    Add a new member to the database.

    Args:
        name (str): Member name

    Returns:
        bool: True if member was added successfully, False otherwise
    """
    connection = get_db_connection()
    if connection is None:
        return False
    cursor = connection.cursor()
    try:
        cursor.execute("INSERT INTO members (name) VALUES (%s)", (name,))
        connection.commit()
        return True
    except Error as e:
        print(f"Error adding member: {e}")
        return False
    finally:
        cursor.close()
        connection.close()

def get_activity_log():
    """
    Retrieve activity log entries from the database.

    Returns:
        list: List of formatted activity log strings with timestamps
    """
    connection = get_db_connection()
    if connection is None:
        return []
    cursor = connection.cursor(dictionary=True)
    try:
        cursor.execute("SELECT message, timestamp FROM activity_log ORDER BY timestamp DESC")
        logs = cursor.fetchall()
        return [f"{log['timestamp'].strftime('%Y-%m-%d %H:%M')} - {log['message']}" for log in logs]
    except Error as e:
        print(f"Error fetching activity log: {e}")
        return []
    finally:
        cursor.close()
        connection.close()

def add_activity(message):
    """
    Add a new activity log entry to the database.

    Args:
        message (str): Activity message to log
    """
    connection = get_db_connection()
    if connection is None:
        return
    cursor = connection.cursor()
    try:
        cursor.execute("INSERT INTO activity_log (message) VALUES (%s)", (message,))
        connection.commit()
    except Error as e:
        print(f"Error adding activity: {e}")
    finally:
        cursor.close()
        connection.close()

# For backward compatibility, provide dummy data if database is empty
def initialize_sample_data():
    """
    Initialize sample data only if database tables are completely empty.
    This function is kept for backward compatibility but should not add
    conflicting data since proper setup was done via setup_database.py
    """
    connection = get_db_connection()
    if connection is None:
        return
    cursor = connection.cursor()
    try:
        # Check if tasks table is empty
        cursor.execute("SELECT COUNT(*) FROM tasks")
        if cursor.fetchone()[0] == 0:
            print("No tasks found - this should not happen if setup_database.py was run")
            # Only add data if truly empty (which shouldn't happen with proper setup)
            sample_tasks = [
                ("Project Planning", "Plan the quarterly project timeline", "2024-01-15", 30, "2024-02-14", "Alice Johnson", "admin"),
                ("Code Review", "Review pull requests for the new feature", "2024-01-20", 7, "2024-01-27", "Bob Smith", "leader1"),
                ("Testing", "Write unit tests for the authentication module", "2024-01-25", 14, "2024-02-08", "Charlie Brown", "member1")
            ]
            cursor.executemany("""
                INSERT INTO tasks (title, description, start_date, duration, end_date, assigned_to, created_by)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, sample_tasks)

        # Check if members table is empty
        cursor.execute("SELECT COUNT(*) FROM members")
        if cursor.fetchone()[0] == 0:
            print("No members found - this should not happen if setup_database.py was run")
            sample_members = [("Alice Johnson",), ("Bob Smith",), ("Charlie Brown",), ("Diana Wilson",), ("Edward Davis",), ("Fiona Garcia",), ("George Miller",), ("Helen Taylor",)]
            cursor.executemany("INSERT INTO members (name) VALUES (%s)", sample_members)

        # Check if users table is empty
        cursor.execute("SELECT COUNT(*) FROM users")
        if cursor.fetchone()[0] == 0:
            print("No users found - this should not happen if setup_database.py was run")
            sample_users = [
                ("admin", "password", "admin"),
                ("leader1", "password", "leader"),
                ("member1", "password", "member")
            ]
            cursor.executemany("""
                INSERT INTO users (username, password, role)
                VALUES (%s, %s, %s)
            """, sample_users)

        connection.commit()
    except Error as e:
        print(f"Error initializing sample data: {e}")
    finally:
        cursor.close()
        connection.close()

initialize_sample_data()
