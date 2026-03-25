"""
Task Creation Form Module

This module provides a dialog form for creating new tasks/projects.
It allows leaders to assign tasks to team members with deadlines.
"""

import customtkinter as ctk
from datetime import datetime
from database.data import get_members

class TaskCreationForm(ctk.CTkToplevel):
    """
    Modal dialog for creating new tasks.

    Provides form fields for task details and assignment to team members.
    """

    def __init__(self, parent, project_name):
        """
        Initialize the task creation form.

        Args:
            parent: Parent window
            project_name (str): Name of the project/task being created
        """
        super().__init__(parent)
        self.title(f"New Task for: {project_name}")
        self.geometry("450x400")
        self.project_name = project_name

        # Layout configuration
        self.grid_columnconfigure(1, weight=1)

        # Header
        ctk.CTkLabel(self, text=f"Project: {self.project_name}", font=ctk.CTkFont(size=16, weight="bold")).grid(row=0, column=0, columnspan=2, padx=20, pady=(20, 10))

        # Form fields
        ctk.CTkLabel(self, text="Task Name:").grid(row=1, column=0, padx=(20, 5), pady=5, sticky="w")
        self.task_name_entry = ctk.CTkEntry(self, placeholder_text="e.g., 'Implement login page'")
        self.task_name_entry.grid(row=1, column=1, padx=(0, 20), pady=5, sticky="ew")

        ctk.CTkLabel(self, text="Description:").grid(row=2, column=0, padx=(20, 5), pady=5, sticky="w")
        self.task_desc_textbox = ctk.CTkTextbox(self, height=80)
        self.task_desc_textbox.grid(row=2, column=1, padx=(0, 20), pady=5, sticky="ew")

        ctk.CTkLabel(self, text="Assign To:").grid(row=3, column=0, padx=(20, 5), pady=5, sticky="w")
        self.assignee_var = ctk.StringVar(value=get_members()[0])
        self.assignee_menu = ctk.CTkOptionMenu(self, variable=self.assignee_var, values=get_members())
        self.assignee_menu.grid(row=3, column=1, padx=(0, 20), pady=5, sticky="ew")

        ctk.CTkLabel(self, text="Deadline:").grid(row=4, column=0, padx=(20, 5), pady=5, sticky="w")
        self.deadline_entry = ctk.CTkEntry(self, placeholder_text="YYYY-MM-DD")
        self.deadline_entry.grid(row=4, column=1, padx=(0, 20), pady=5, sticky="ew")

        # Action buttons
        button_frame = ctk.CTkFrame(self, fg_color="transparent")
        button_frame.grid(row=5, column=0, columnspan=2, pady=(20, 10))
        self.create_button = ctk.CTkButton(button_frame, text="Create Task", command=self.create_task)
        self.create_button.pack(side="left", padx=10)
        self.cancel_button = ctk.CTkButton(button_frame, text="Cancel", fg_color="gray", command=self.destroy)
        self.cancel_button.pack(side="left", padx=10)

    def create_task(self):
        """Handle task creation and validation."""
        print(f"Creating new task for project: {self.project_name}")
        print(f"  Task Name: {self.task_name_entry.get()}")
        print(f"  Description: {self.task_desc_textbox.get('1.0', 'end-1c')}")
        print(f"  Assigned To: {self.assignee_var.get()}")
        print(f"  Deadline: {self.deadline_entry.get()}")
        self.destroy()
