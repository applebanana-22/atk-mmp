"""
WorkSync - Role-Based Work From Home Management System

This is the main application file for WorkSync, a comprehensive GUI application
for managing work-from-home operations with role-based access control.

Features:
- Role-based UI (Admin, Leader, Member)
- Task management and assignment
- Attendance tracking
- Activity logging
- Daily reports and leave requests

The application uses CustomTkinter for modern GUI design and MySQL for data persistence.
"""

import customtkinter as ctk
from tkinter import messagebox
from database.login import verify_user
from admin.attendance import AttendanceFrame as AdminAttendanceFrame
from admin.member_list import MemberListFrame
from member.daily_report import DailyReportFrame
from member.leave_request import LeaveRequestFrame
from leader.placeholder import PlaceholderFrame
from leader.task import TaskFrame as LeaderTaskFrame
from member.task import TaskFrame as MemberTaskFrame
from activity import ActivityFrame  # Unified activity frame for all roles
from database.data import get_tasks, get_members, get_activity_log

class TeamsUI(ctk.CTk):
    """
    Main application window for WorkSync.

    This class manages the overall application state, user authentication,
    and navigation between different role-based interfaces.
    """

    def __init__(self):
        """Initialize the main application window and UI components."""
        super().__init__()

        # Window configuration
        self.title("WorkSync – Role-Based UI")
        self.geometry("1200x750")
        self.minsize(1000, 600)

        # User state variables
        self.current_role = "Member"
        self.current_user = None
        self.current_page = None
        self.office_count_val = 12
        self.wfh_count_val = 8
        self.user_status = None

        # Layout configuration
        self.grid_rowconfigure(0, weight=1)
        self.grid_columnconfigure(0, weight=1)

        # Create UI frames
        self.login_frame = ctk.CTkFrame(self, corner_radius=20)
        self.login_frame.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        self.create_login_ui()

        self.dashboard_container = ctk.CTkFrame(self, fg_color="transparent")
        self.dashboard_container.grid_rowconfigure(1, weight=1)
        self.dashboard_container.grid_columnconfigure(1, weight=1)

        # Top bar setup
        self.top_bar = ctk.CTkFrame(self.dashboard_container, height=70, corner_radius=0, fg_color=("#1f2937", "#1f2937"))
        self.top_bar.grid(row=0, column=0, columnspan=2, sticky="ew")
        self.top_bar.grid_columnconfigure(2, weight=1)
        self.top_bar.grid_columnconfigure(3, weight=0)
        self.top_bar.grid_columnconfigure(4, weight=0)
        self.create_top_bar()

        # Sidebar and content area setup
        self.sidebar_frame = None
        self.content_frame = ctk.CTkFrame(self.dashboard_container, fg_color="transparent")
        self.content_frame.grid(row=1, column=1, sticky="nsew")
        self.content_frame.grid_rowconfigure(0, weight=1)
        self.content_frame.grid_columnconfigure(0, weight=1)

        # Initially show login screen
        self.dashboard_container.grid_forget()
        self.login_frame.grid(row=0, column=0, sticky="nsew")

    def create_login_ui(self):
        """Create and configure the login screen UI components."""
        self.login_frame.grid_rowconfigure(0, weight=1)
        self.login_frame.grid_rowconfigure(4, weight=1)
        self.login_frame.grid_columnconfigure(0, weight=1)
        self.login_frame.grid_columnconfigure(2, weight=1)

        # Login card container
        self.login_card = ctk.CTkFrame(self.login_frame, width=400, height=500, corner_radius=20)
        self.login_card.grid(row=1, column=1, padx=20, pady=20, sticky="nsew")
        self.login_card.grid_propagate(False)

        # Login form elements
        ctk.CTkLabel(self.login_card, text="⚡ WorkSync", font=ctk.CTkFont(size=32, weight="bold"), text_color=("#2ecc71", "#2ecc71")).pack(pady=(40, 20))
        ctk.CTkLabel(self.login_card, text="Sign in to continue", font=ctk.CTkFont(size=14), text_color=("gray50", "gray60")).pack(pady=(0, 20))

        self.username_entry = ctk.CTkEntry(self.login_card, placeholder_text="Email", width=280, height=45, corner_radius=12)
        self.username_entry.pack(pady=10, padx=20)

        self.password_entry = ctk.CTkEntry(self.login_card, placeholder_text="Password", width=280, height=45, corner_radius=12, show="•")
        self.password_entry.pack(pady=10, padx=20)

        self.login_button = ctk.CTkButton(self.login_card, text="Login", width=280, height=45, corner_radius=12, font=ctk.CTkFont(size=14, weight="bold"), command=self.on_login)
        self.login_button.pack(pady=20, padx=20)

        ctk.CTkLabel(self.login_card, text="(Just click Login – no credentials needed)", font=ctk.CTkFont(size=11), text_color=("gray50", "gray60")).pack(pady=(10, 0))


    def on_login(self):
        """Handle user login authentication and role assignment."""
        username = self.username_entry.get().strip()
        password = self.password_entry.get().strip()

        # Default credentials for demo
        if not username:
            username = "admin"
        if not password:
            password = "admin"

        # Verify credentials
        logged_in, db_role = verify_user(username, password)
        if not logged_in:
            messagebox.showerror("Login Failed", "Invalid username or password.")
            self.password_entry.delete(0, "end")
            return

        # Set user session data
        self.current_user = username
        self.user_role = db_role.lower() if isinstance(db_role, str) and db_role.strip() else "member"
        self.current_role = self.user_role

        # Ensure valid role
        if self.current_role not in ("admin", "leader", "member"):
            self.current_role = "member"

        # Set default work status based on role
        if self.current_role == "admin":
            self.on_status_change("🏢 Office")
        elif self.current_role == "leader":
            self.on_status_change("🏢 Office")
        else:
            self.on_status_change("🏠 WFH")

        # Update UI with user info
        self.user_label.configure(text=f"{username[:12]} | {self.current_role}")
        self.avatar_label.configure(text=username[0].upper())

        # Switch to dashboard
        self.build_sidebar()
        self.login_frame.grid_forget()
        self.dashboard_container.grid(row=0, column=0, sticky="nsew")
        self.show_default_page()

    def create_top_bar(self):
        """Create the top navigation bar with search and user controls."""
        ctk.CTkLabel(self.top_bar, text="⚡ WorkSync", font=ctk.CTkFont(size=20, weight="bold"), text_color=("gray10", "gray90")).grid(row=0, column=0, padx=(20, 10), pady=20, sticky="w")
        ctk.CTkEntry(self.top_bar, placeholder_text="🔍 Search...", width=250, height=36, corner_radius=18).grid(row=0, column=1, padx=15, pady=20, sticky="w")

        # Status and user info container
        status_container = ctk.CTkFrame(self.top_bar, fg_color="transparent")
        status_container.grid(row=0, column=3, padx=10, pady=20)
        self.office_count_label = ctk.CTkLabel(status_container, text=f"🏢 Office: {self.office_count_val}", font=ctk.CTkFont(size=13, weight="bold"), text_color="#2ecc71")
        self.office_count_label.pack(side="left", padx=8)
        self.wfh_count_label = ctk.CTkLabel(status_container, text=f"🏠 WFH: {self.wfh_count_val}", font=ctk.CTkFont(size=13, weight="bold"), text_color="#3498db")
        self.wfh_count_label.pack(side="left", padx=8)
        profile_frame = ctk.CTkFrame(self.top_bar, fg_color="transparent")
        profile_frame.grid(row=0, column=5, padx=(15, 25), pady=20)
        self.avatar = ctk.CTkFrame(profile_frame, width=38, height=38, corner_radius=19, fg_color=("#4a7c59", "#2c5a3e"))
        self.avatar.pack(side="left", padx=(0, 8))
        self.avatar_label = ctk.CTkLabel(self.avatar, text="JD", font=ctk.CTkFont(size=14, weight="bold"), text_color="white")
        self.avatar_label.place(relx=0.5, rely=0.5, anchor="center")
        self.user_label = ctk.CTkLabel(profile_frame, text="Jamie D. | member", font=ctk.CTkFont(size=13, weight="bold"), text_color="white")
        self.user_label.pack(side="left")
        
    def build_sidebar(self):
        if self.sidebar_frame:
            self.sidebar_frame.destroy()
        self.sidebar_frame = ctk.CTkFrame(self.dashboard_container, width=220, corner_radius=0, fg_color=("#253341", "#253341"))
        self.sidebar_frame.grid(row=1, column=0, sticky="nsew")
        self.sidebar_frame.grid_propagate(False)
        self.sidebar_frame.grid_rowconfigure(0, weight=0)
        for i in range(1, 10):
            self.sidebar_frame.grid_rowconfigure(i, weight=0)
        self.sidebar_frame.grid_rowconfigure(99, weight=1)
        self.sidebar_frame.grid_rowconfigure(100, weight=0)
        self.sidebar_frame.grid_rowconfigure(101, weight=0)
        ctk.CTkLabel(self.sidebar_frame, text="MENU", font=ctk.CTkFont(size=12, weight="bold"), text_color=("#e5e7eb", "#e5e7eb")).grid(row=0, column=0, padx=20, pady=(25, 15), sticky="w")
        row = 1
        if self.current_role == "admin":
            buttons = [
                ("📊  Dashboard", self.show_dashboard),
                ("📰  Activity", self.show_activity),
                ("👥  Member List", self.show_member_list),
                ("📅  Attendance", self.show_attendance),
            ]
        elif self.current_role == "leader":
            buttons = [
                ("📊  Dashboard", self.show_dashboard),
                ("📰  Activity", self.show_activity),
                ("✅  Tasks", self.show_tasks_leader),
                ("📁  Project", self.show_placeholder, "Project Management"),
                ("🏠  WFH Schedule", self.show_placeholder, "WFH Schedule"),
                ("📅  Attendance", self.show_attendance),
            ]
        else:
            buttons = [
                ("📊  Dashboard", self.show_dashboard),
                ("📰  Activity", self.show_activity),
                ("✅  Tasks", self.show_tasks_member),
                ("📈  Daily Report", self.show_daily_report),
                ("🏖️  Leave Request", self.show_leave_request),
            ]
        for text, command, *args in buttons:
            btn = ctk.CTkButton(self.sidebar_frame, text=text, anchor="w", font=ctk.CTkFont(size=14), height=44, corner_radius=12, fg_color=("#2b3d50", "#1f2d3f"), text_color=("#f8fafc", "#f8fafc"), hover_color=("#374962", "#334155"))
            if args:
                btn.configure(command=lambda cmd=command, arg=args[0]: cmd(arg))
            else:
                btn.configure(command=command)
            btn.grid(row=row, column=0, padx=15, pady=6, sticky="ew")
            row += 1
        status_section = ctk.CTkFrame(self.sidebar_frame, fg_color="transparent")
        status_section.grid(row=100, column=0, padx=15, pady=(0, 10), sticky="ew")
        ctk.CTkLabel(status_section, text="Your Status", font=ctk.CTkFont(size=12, weight="bold"), text_color=("gray40", "gray60")).pack(anchor="w", pady=(0, 8))
        self.status_selector = ctk.CTkSegmentedButton(status_section, values=["🏢 Office", "🏠 WFH"], command=self.on_status_change, font=ctk.CTkFont(size=13, weight="bold"), selected_color=("#2ecc71", "#2c7a4d"), unselected_color=("gray80", "gray25"), selected_hover_color=("#27ae60", "#1f6e43"), corner_radius=18, height=36)
        self.status_selector.pack(fill="x")
        ctk.CTkButton(self.sidebar_frame, text="🚪  Logout", anchor="w", font=ctk.CTkFont(size=14, weight="bold"), height=44, corner_radius=12, fg_color=("#2b3d50", "#2b3d50"), hover_color=("#374962", "#374962"), text_color=("#ffffff", "#ffffff"), command=self.on_logout).grid(row=101, column=0, padx=15, pady=(8, 20), sticky="ew")
    def show_frame(self, frame_class, *args):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        self.current_page = frame_class(self.content_frame, *args) if args else frame_class(self.content_frame)
        self.current_page.pack(fill="both", expand=True)
    def show_default_page(self):
        self.show_dashboard()
    def show_dashboard(self):
        self.show_frame(PlaceholderFrame, "Dashboard – Coming Soon")
    def show_activity(self):
        current_user = self.current_user or "Jamie D."
        # Use unified ActivityFrame for all roles
        self.show_frame(ActivityFrame, self.current_role, current_user)
    def show_member_list(self):
        self.show_frame(MemberListFrame)
    def show_attendance(self):
        if self.current_role == "admin":
            self.show_frame(AdminAttendanceFrame, self.current_role)
        else:
            # For leader, we can use the same as admin for now
            self.show_frame(AdminAttendanceFrame, self.current_role)
    def show_daily_report(self):
        self.show_frame(DailyReportFrame)
    def show_leave_request(self):
        self.show_frame(LeaveRequestFrame)
    def show_tasks_member(self):
        current_user = self.current_user or "Jamie D."
        self.show_frame(MemberTaskFrame, "member", current_user, self)
    def show_tasks_leader(self):
        current_user = self.current_user or "Jamie D."
        self.show_frame(LeaderTaskFrame, "leader", current_user, self)
    def show_placeholder(self, title):
        self.show_frame(PlaceholderFrame, title)
    def on_status_change(self, selected_value):
        if not selected_value:
            return
        new_status = "office" if selected_value == "🏢 Office" else "wfh"
        if self.user_status == new_status:
            return
        if self.user_status == "office":
            self.office_count_val -= 1
        elif self.user_status == "wfh":
            self.wfh_count_val -= 1
        if new_status == "office":
            self.office_count_val += 1
        else:
            self.wfh_count_val += 1
        self.user_status = new_status
        self.office_count_label.configure(text=f"🏢 Office: {self.office_count_val}")
        self.wfh_count_label.configure(text=f"🏠 WFH: {self.wfh_count_val}")
    def on_logout(self):
        self.dashboard_container.grid_forget()
        self.login_frame.grid(row=0, column=0, sticky="nsew")
        self.username_entry.delete(0, "end")
        self.password_entry.delete(0, "end")
        self.user_label.configure(text="Jamie D. | member")
        self.avatar_label.configure(text="JD")
        self.current_role = "member"
        self.current_user = None
        self.reset_dashboard_state()
    def reset_dashboard_state(self):
        self.office_count_val = 12
        self.wfh_count_val = 8
        self.user_status = None
        self.office_count_label.configure(text=f"🏢 Office: {self.office_count_val}")
        self.wfh_count_label.configure(text=f"🏠 WFH: {self.wfh_count_val}")
        if hasattr(self, 'status_selector'):
            self.status_selector.set("")

    def open_task_creation_form(self, project_name):
        from leader.task_creation_form import TaskCreationForm
        task_form = TaskCreationForm(self, project_name)

if __name__ == "__main__":
    app = TeamsUI()
    app.mainloop()
