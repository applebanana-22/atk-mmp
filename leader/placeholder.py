"""
Placeholder Frame Module

This module provides a simple placeholder frame for UI sections
that are not yet implemented.
"""

import customtkinter as ctk

class PlaceholderFrame(ctk.CTkFrame):
    """
    A simple placeholder frame that displays a title.

    Used for UI sections that are planned but not yet implemented.
    """

    def __init__(self, parent, title):
        """
        Initialize the placeholder frame.

        Args:
            parent: Parent widget
            title (str): Title text to display
        """
        super().__init__(parent, fg_color="transparent")
        ctk.CTkLabel(self, text=title, font=ctk.CTkFont(size=24, weight="bold")).pack(pady=50)
