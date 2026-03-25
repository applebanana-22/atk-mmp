"""
Unified Activity Feed Module

This module provides the activity feed functionality for all user roles.
It displays notifications about upcoming task deadlines and recent activities,
adapting its behavior based on the user's role (admin, leader, member).
"""

import customtkinter as ctk
from datetime import datetime
from database.data import get_tasks, get_activity_log

class ActivityFrame(ctk.CTkScrollableFrame):
    """
    Unified activity feed frame for displaying notifications and recent activities.

    Shows task deadline notifications and activity logs based on user role:
    - Members: See only their assigned tasks
    - Leaders: See tasks assigned to others in their team
    - Admins: See all tasks and activity logs
    """

    def __init__(self, parent, role, current_user="Jamie D."):
        """
        Initialize the activity frame.

        Args:
            parent: Parent widget
            role (str): User role ('admin', 'leader', 'member')
            current_user (str): Current logged-in user name
        """
        super().__init__(parent, fg_color="transparent")
        self.role = role
        self.current_user = current_user

        # Header
        ctk.CTkLabel(self, text="Activity Feed", font=ctk.CTkFont(size=24, weight="bold")).pack(anchor="w", padx=20, pady=20)

        # Content container
        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.pack(fill="both", expand=True, padx=20, pady=10)
        self.refresh_activity()

    def refresh_activity(self):
        """Refresh and display current activity notifications based on user role."""
        # Clear existing content
        for widget in self.container.winfo_children():
            widget.destroy()

        notifications = []
        today = datetime.now().date()

        # Check for upcoming task deadlines based on role
        for task in get_tasks():
            try:
                # Handle both string and date object formats from database
                end_date_str = task["end_date"]
                if isinstance(end_date_str, str):
                    end_date = datetime.strptime(end_date_str, "%Y-%m-%d").date()
                else:
                    # Already a date object from MySQL connector
                    end_date = end_date_str
                
                days_left = (end_date - today).days
                if 0 <= days_left <= 3:
                    # Role-based notification filtering
                    if self.role == "member" and task["assigned_to"] == self.current_user:
                        # Members see only their own tasks
                        notifications.append(f"Task '{task['title']}' is due in {days_left} day(s).")
                    elif self.role == "leader" and task["assigned_to"] != self.current_user:
                        # Leaders see tasks assigned to others
                        notifications.append(f"Task '{task['title']}' assigned to {task['assigned_to']} is due in {days_left} day(s).")
                    elif self.role == "admin":
                        # Admins see all tasks
                        notifications.append(f"Task '{task['title']}' assigned to {task['assigned_to']} is due in {days_left} day(s).")
            except (ValueError, TypeError):
                # Skip tasks with invalid date format
                continue

        # Add activity log for admin users only
        if self.role == "admin":
            notifications.extend(get_activity_log()[:10])

        # Display notifications or empty message
        if not notifications:
            ctk.CTkLabel(self.container, text="No new notifications.").pack(pady=20)
        else:
            for note in notifications:
                card = ctk.CTkFrame(self.container, corner_radius=12, fg_color=("gray94", "gray20"))
                card.pack(fill="x", pady=5, padx=5)
                ctk.CTkLabel(card, text=note, font=ctk.CTkFont(size=13), wraplength=500, justify="left").pack(padx=15, pady=10)