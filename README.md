# Work From Home (WFH) Project

## Project Structure

The codebase has been reorganized into role-based folders for easier development and maintenance:

- **admin/**: Admin-specific functionalities
  - User registration and member management
  - Attendance overview and PDF export
  - Activity feed (role-based)

- **leader/**: Leader-specific functionalities
  - Project and task management
  - WFH schedule creation
  - Team attendance monitoring
  - Daily reports review
  - Overtime management
  - Activity feed (role-based)

- **member/**: Member-specific functionalities
  - Daily task reports
  - Check-in/check-out
  - Leave requests
  - Overtime tracking
  - WFH schedule viewing
  - Activity feed (role-based)

- **activity.py**: Unified activity feed module
  - Role-adaptive notifications
  - Task deadline alerts
  - Activity logging (admin only)

- **database/**: Data management and authentication
  - Global data structures (tasks, members, activity log)
  - User login verification

- **main.py**: Main application entry point with role-based UI

## Team Members
- Yin Yin Kyaw → LeaderDashboard / User Dashboard & Design
- Aung Thura Khant → Data Integration + Project Structure + Database

## Features by Role

### Admin (wtza)
- User Registration: Register users with roles (leader, member)
- Team Management: Create teams and assign members
- Attendance: View/export member attendance reports
- Activity: CRUD operations on activities

### Leader (hwy)
- Project Management: Create/update/view projects with timelines and status
- Task Assignment: Assign/update tasks to members and track progress
- WFH Schedule: Create/update/view WFH schedules
- Attendance: Monitor member attendance
- Daily Reports: View member daily task reports
- Overtime: View and notify about overtime
- Activity: CRUD operations

### Member (EKM)
- Daily Reports: Create/update/view personal daily tasks
- Check-in/Check-out: Daily attendance tracking
- Overtime: Track worked overtime
- WFH Schedule: View personal WFH schedules
- Emergency WFH: Report emergencies or request schedule changes
- Leave Management: Request and track leave approvals
- Activity: View-only access

## Getting Started

### Prerequisites
- Python 3.8 or higher
- MySQL Server installed and running

### Installation
1. Clone or download the project
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate the virtual environment:
   - Windows: `.venv\Scripts\activate`
   - Linux/Mac: `source .venv/bin/activate`
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Set up MySQL Database:
   - Create a database named `work_sync`
   - Update the database configuration in `database/data.py`:
     ```python
     DB_CONFIG = {
         'host': 'localhost',
         'user': 'your_mysql_username',
         'password': 'your_mysql_password',
         'database': 'work_sync'
     }
     ```
   - The application will automatically create the necessary tables on first run.

6. Run the application:
   ```bash
   python main.py
   ```

### VS Code Setup
The project includes VS Code configuration files (`.vscode/settings.json` and `.vscode/launch.json`) that automatically configure the Python interpreter to use the virtual environment. If VS Code doesn't automatically detect the interpreter, you can manually select it by:
1. Opening Command Palette (Ctrl+Shift+P)
2. Typing "Python: Select Interpreter"
3. Choosing the `.venv` environment

### Login Credentials
- Admin: username "admin", password "admin"
- Leader: username "leader", password "leader"  
- Member: any other credentials (will be treated as member role)

### Database Migration
The application has been updated to use MySQL instead of in-memory data structures. All data is now persisted in the database, and the application will initialize with sample data if the database is empty.