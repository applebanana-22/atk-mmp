import customtkinter as ctk
from tkinter import messagebox
from data import tasks, next_task_id, members, add_activity
from ui.task_creation_form import TaskCreationForm

class TaskFrame(ctk.CTkScrollableFrame):
    def __init__(self, parent, mode, current_user, app=None):
        super().__init__(parent, fg_color="transparent")
        self.mode = mode
        self.current_user = current_user
        self.app = app
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=20, pady=20)
        view_title = "Projects" if self.mode == "leader" else "Tasks"
        button_text = "+ Create New Project" if self.mode == "leader" else "+ New Task"
        ctk.CTkLabel(header, text=view_title, font=ctk.CTkFont(size=24, weight="bold")).pack(side="left")
        ctk.CTkButton(header, text=button_text, command=self.show_create_dialog).pack(side="right")
        self.tasks_container = ctk.CTkFrame(self, fg_color="transparent")
        self.tasks_container.pack(fill="both", expand=True, padx=20, pady=10)
        self.refresh_task_list()
    def refresh_task_list(self):
        for widget in self.tasks_container.winfo_children():
            widget.destroy()
        if self.mode == "member":
            filtered = [t for t in tasks if t["assigned_to"] == self.current_user]
        else:
            filtered = tasks
        if not filtered:
            ctk.CTkLabel(self.tasks_container, text="No tasks found.").pack(pady=20)
            return
        for task in filtered:
            task_card = ctk.CTkFrame(self.tasks_container, corner_radius=12, fg_color=("gray94", "gray20"))
            task_card.pack(fill="x", pady=8, padx=5)
            task_card.grid_columnconfigure(1, weight=1)
            title_button = ctk.CTkButton(
                task_card,
                text=task["title"],
                font=ctk.CTkFont(size=15, weight="bold"),
                fg_color="transparent",
                text_color=("gray10", "gray90"),
                hover_color=("gray85", "gray25"),
                anchor="w"
            )
            title_button.grid(row=0, column=0, padx=15, pady=(10, 0), sticky="w")
            if self.mode == "leader" and self.app:
                title_button.configure(command=lambda p=task["title"]: self.app.open_task_creation_form(p))
                assignee_label = ctk.CTkLabel(task_card, text=f"Assigned to: {task['assigned_to']}", font=ctk.CTkFont(size=12), text_color="gray")
                assignee_label.grid(row=0, column=1, padx=15, pady=(10, 0), sticky="e")
            desc_label = ctk.CTkLabel(task_card, text=task["description"], font=ctk.CTkFont(size=12), wraplength=400, justify="left")
            desc_label.grid(row=1, column=0, columnspan=2, padx=15, pady=(5, 0), sticky="w")
            dates = f"Start: {task['start_date']} | Duration: {task['duration']} day(s) | End: {task['end_date']}"
            date_label = ctk.CTkLabel(task_card, text=dates, font=ctk.CTkFont(size=11), text_color="gray")
            date_label.grid(row=2, column=0, columnspan=2, padx=15, pady=(0, 10), sticky="w")
            if self.mode == "leader":
                button_frame = ctk.CTkFrame(task_card, fg_color="transparent")
                button_frame.grid(row=3, column=1, sticky="e", padx=15, pady=5)
                ctk.CTkButton(button_frame, text="View", width=60).pack(side="left", padx=5)
                ctk.CTkButton(button_frame, text="Update", width=60).pack(side="left", padx=5)
                ctk.CTkButton(button_frame, text="Delete", width=60, fg_color="#c0392b", hover_color="#e74c3c").pack(side="left", padx=5)
    def show_create_dialog(self):
        dialog = ctk.CTkToplevel(self)
        dialog.title("Create New Task")
        dialog.geometry("500x500")
        dialog.resizable(False, False)
        dialog.attributes("-topmost", True)
        ctk.CTkLabel(dialog, text="Title:", font=ctk.CTkFont(size=14)).pack(pady=(10, 0))
        title_entry = ctk.CTkEntry(dialog, width=300)
        title_entry.pack(pady=5)
        ctk.CTkLabel(dialog, text="Description:", font=ctk.CTkFont(size=14)).pack(pady=(10, 0))
        desc_text = ctk.CTkTextbox(dialog, height=100, width=300)
        desc_text.pack(pady=5)
        ctk.CTkLabel(dialog, text="Start Date (YYYY-MM-DD):", font=ctk.CTkFont(size=14)).pack(pady=(10, 0))
        start_entry = ctk.CTkEntry(dialog, width=200)
        start_entry.pack(pady=5)
        ctk.CTkLabel(dialog, text="Duration (days):", font=ctk.CTkFont(size=14)).pack(pady=(10, 0))
        duration_entry = ctk.CTkEntry(dialog, width=100)
        duration_entry.pack(pady=5)
        ctk.CTkLabel(dialog, text="End Date (YYYY-MM-DD):", font=ctk.CTkFont(size=14)).pack(pady=(10, 0))
        end_entry = ctk.CTkEntry(dialog, width=200)
        end_entry.pack(pady=5)
        assignee_var = ctk.StringVar()
        if self.mode == "leader":
            ctk.CTkLabel(dialog, text="Assign to:", font=ctk.CTkFont(size=14)).pack(pady=(10, 0))
            assignee_menu = ctk.CTkOptionMenu(dialog, values=members, variable=assignee_var)
            assignee_menu.pack(pady=5)
        def create_task():
            title = title_entry.get().strip()
            description = desc_text.get("1.0", "end-1c").strip()
            start = start_entry.get().strip()
            duration = duration_entry.get().strip()
            end = end_entry.get().strip()
            if not title or not start or not duration or not end:
                messagebox.showerror("Error", "Please fill all required fields.")
                return
            try:
                dur = int(duration)
            except:
                messagebox.showerror("Error", "Duration must be a number.")
                return
            assignee = assignee_var.get() if self.mode == "leader" else self.current_user
            if not assignee:
                assignee = self.current_user
            global next_task_id
            new_task = {
                "id": next_task_id,
                "title": title,
                "description": description,
                "start_date": start,
                "duration": dur,
                "end_date": end,
                "assigned_to": assignee,
                "created_by": self.current_user
            }
            tasks.append(new_task)
            next_task_id += 1
            add_activity(f"New task '{title}' created by {self.current_user} for {assignee}")
            dialog.destroy()
            self.refresh_task_list()
            messagebox.showinfo("Success", "Task created successfully!")
        ctk.CTkButton(dialog, text="Create", command=create_task).pack(pady=20)
