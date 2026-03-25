import customtkinter as ctk
from datetime import datetime
from data import tasks, activity_log

class ActivityFrame(ctk.CTkScrollableFrame):
    def __init__(self, parent, role, current_user="Jamie D."):
        super().__init__(parent, fg_color="transparent")
        self.role = role
        self.current_user = current_user
        ctk.CTkLabel(self, text="Activity Feed", font=ctk.CTkFont(size=24, weight="bold")).pack(anchor="w", padx=20, pady=20)
        self.container = ctk.CTkFrame(self, fg_color="transparent")
        self.container.pack(fill="both", expand=True, padx=20, pady=10)
        self.refresh_activity()

    def refresh_activity(self):
        for widget in self.container.winfo_children():
            widget.destroy()
        notifications = []
        today = datetime.now().date()
        for task in tasks:
            try:
                end_date = datetime.strptime(task["end_date"], "%Y-%m-%d").date()
                days_left = (end_date - today).days
                if 0 <= days_left <= 3:
                    if self.role == "member" and task["assigned_to"] == self.current_user:
                        notifications.append(f"Task '{task['title']}' is due in {days_left} day(s).")
                    elif self.role == "leader" and task["assigned_to"] != self.current_user:
                        notifications.append(f"Task '{task['title']}' assigned to {task['assigned_to']} is due in {days_left} day(s).")
                    elif self.role == "admin":
                        notifications.append(f"Task '{task['title']}' assigned to {task['assigned_to']} is due in {days_left} day(s).")
            except:
                pass
        if self.role == "admin":
            notifications.extend(activity_log[:10])
        if not notifications:
            ctk.CTkLabel(self.container, text="No new notifications.").pack(pady=20)
        else:
            for note in notifications:
                card = ctk.CTkFrame(self.container, corner_radius=12, fg_color=("gray94", "gray20"))
                card.pack(fill="x", pady=5, padx=5)
                ctk.CTkLabel(card, text=note, font=ctk.CTkFont(size=13), wraplength=500, justify="left").pack(padx=15, pady=10)
