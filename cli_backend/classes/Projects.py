from datetime import date
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from .task import Task
    from .document import Document
    from .User import User, Admin, ProjectManager, SiteEngineer, Client


class Project:
    # --- Report Stack ---
    @property
    def reports(self):
        return self._reports

    def add_report(self, report_content: str, visibility = "admin"):
        """
        Add a report to the stack.
        visibility: string or list of roles (e.g. 'admin', ['admin', 'manager'])
        """
        # Normalize visibility to list
        if isinstance(visibility, str):
            if visibility == "admin_manager":
                vis = ["admin", "manager"]
            else:
                vis = [visibility]
        elif isinstance(visibility, list):
            vis = [str(v).lower() for v in visibility]
        else:
            vis = ["admin"]
        self._reports.append({
            "content": report_content,
            "visibility": vis,
            "timestamp": date.today().isoformat(),
        })
        print(f"[Project] Added report (visibility: {vis})")

    def get_reports(self, role: str = "admin"):
        """
        Get all reports visible to the given role.
        role: 'admin', 'manager', 'engineer', 'client', 'vendor', 'material_manager', 'finance', 'guest', etc.
        Each report's 'visibility' is a list of allowed roles (normalized).
        """
        role = str(role).lower()
        valid_roles = {
            "admin", "manager", "engineer", "client", "vendor", "material_manager", "finance", "guest"
        }
        if role not in valid_roles:
            return []
        visible_reports = []
        for r in self._reports:
            vis = r.get("visibility", ["admin"])
            if isinstance(vis, str):
                vis = [vis]
            if role in vis:
                visible_reports.append(r)
        return visible_reports
    # --- Getters and Setters ---
    @property
    def id(self):
        return self.project_id

    @id.setter
    def id(self, value):
        self.project_id = value

    @property
    def get_name(self):
        return self.name

    @get_name.setter
    def set_name(self, value):
        self.name = value

    @property
    def get_start_date(self):
        return self.start_date

    @get_start_date.setter
    def set_start_date(self, value):
        self.start_date = value

    @property
    def get_end_date(self):
        return self.end_date

    @get_end_date.setter
    def set_end_date(self, value):
        self.end_date = value

    @property
    def get_budget(self):
        return self.budget

    @get_budget.setter
    def set_budget(self, value):
        self.budget = value

    @property
    def get_manager(self):
        return self.manager

    @get_manager.setter
    def set_manager(self, value):
        self.manager = value

    @property
    def get_current_expense(self):
        return self.current_expense

    @get_current_expense.setter
    def set_current_expense(self, value):
        self.current_expense = value

    @property
    def get_status(self):
        return self.status

    @get_status.setter
    def set_status(self, value):
        self.status = value

    @property
    def get_tasks(self):
        return self.tasks

    @get_tasks.setter
    def set_tasks(self, value):
        self.tasks = value

    @property
    def get_documents(self):
        return self.documents

    @get_documents.setter
    def set_documents(self, value):
        if isinstance(value, list):
            self.documents = value
        else:
            self.documents = [value]

    @property
    def get_assigned_users(self):
        return self.assigned_users

    @get_assigned_users.setter
    def set_assigned_users(self, value):
        if isinstance(value, list):
            self.assigned_users = value
        else:
            self.assigned_users = [value]

    def __init__(
        self,
        project_id: int,
        name: str,
        start_date: date,
        end_date: date,
        budget: float,
        manager: 'User',  # Admin or ProjectManager responsible
        current_expense: float = 0.0,
        status: str = "NotStarted",
    ):
        from .User import Admin, ProjectManager

        if not isinstance(manager, (Admin, ProjectManager)):
            raise ValueError("Manager must be Admin or ProjectManager")

        self.project_id = project_id
        self.name = name
        self.start_date = start_date
        self.end_date = end_date
        self.budget = budget
        self.manager = manager
        self.current_expense = current_expense
        self.status = status  # NotStarted, InProgress, Completed
        self.tasks = []
        self.documents = []
        self.assigned_users = []
        self._reports = []  # Stack of reports (dict: content, visibility, timestamp)

    # ------------------------
    # Task Methods
    # ------------------------
    def add_task(self, task: 'Task', assigned_by: 'User') -> None:
        # Type check
        if not hasattr(task, 'title') or not hasattr(task, 'status'):
            raise TypeError("Invalid Task object")
        if not hasattr(assigned_by, 'get_role_permissions') or not hasattr(assigned_by, 'name'):
            raise TypeError("Invalid User object for assigned_by")
        if assigned_by != self.manager and "assign_tasks" not in (assigned_by.get_role_permissions() or []):
            raise PermissionError(f"{getattr(assigned_by, 'name', 'Unknown')} cannot assign tasks to this project")
        self.tasks.append(task)
        print(f"Task '{task.title}' added to project '{self.name}' by {assigned_by.name}")

    def remove_task(self, task_id: int) -> None:
        self.tasks = [t for t in self.tasks if t.task_id != task_id]
        print(f"Task ID {task_id} removed from project '{self.name}'")

    # ------------------------
    # Status Methods
    # ------------------------
    def update_status(self, status: str) -> None:
        if status not in ["NotStarted", "InProgress", "Completed"]:
            raise ValueError("Invalid status")
        self.status = status
        print(f"Project '{self.name}' status updated to {self.status}")

    def calculate_progress(self) -> float:
        if not self.tasks:
            return 0.0
        completed_tasks = sum(1 for t in self.tasks if t.status == "Completed")
        return (completed_tasks / len(self.tasks)) * 100

    # ------------------------
    # Document Methods
    # ------------------------
    def add_document(self, doc: 'Document', uploaded_by: 'User') -> None:
        if not hasattr(doc, 'name'):
            raise TypeError("Invalid Document object")
        if not hasattr(uploaded_by, 'get_role_permissions') or not hasattr(uploaded_by, 'name'):
            raise TypeError("Invalid User object for uploaded_by")
        if uploaded_by != self.manager and "upload_document" not in (uploaded_by.get_role_permissions() or []):
            raise PermissionError(f"{getattr(uploaded_by, 'name', 'Unknown')} cannot upload documents for this project")
        self.documents.append(doc)
        print(f"Document '{doc.name}' added to project '{self.name}' by {uploaded_by.name}")

    # ------------------------
    # User Assignment
    # ------------------------
    def assign_user(self, user: 'User', assigned_by: 'User') -> None:
        if not hasattr(user, 'name'):
            raise TypeError("Invalid User object for user")
        if not hasattr(assigned_by, 'get_role_permissions') or not hasattr(assigned_by, 'name'):
            raise TypeError("Invalid User object for assigned_by")
        if assigned_by != self.manager and "manage_projects" not in (assigned_by.get_role_permissions() or []):
            raise PermissionError(f"{getattr(assigned_by, 'name', 'Unknown')} cannot assign users to this project")
        if user not in self.assigned_users:
            self.assigned_users.append(user)
            print(f"User '{user.name}' assigned to project '{self.name}' by {assigned_by.name}")

    # ------------------------
    # Representation
    # ------------------------
    def __repr__(self):
        return (f"<Project {self.project_id}: {self.name}, Manager={self.manager.name}, "
                f"Status={self.status}, Progress={self.calculate_progress():.1f}%>")