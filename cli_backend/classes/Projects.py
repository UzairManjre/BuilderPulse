from datetime import date
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from .task import Task
    from .document import Document
    from .User import User, Admin, ProjectManager, SiteEngineer, Client


class Project:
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
        self.documents.append(value)

    @property
    def get_assigned_users(self):
        return self.assigned_users

    @get_assigned_users.setter
    def set_assigned_users(self, value):
        self.assigned_users = value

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
        self.tasks: List['Task'] = []
        self.documents: List['Document'] = []
        self.assigned_users: List['User'] = []

    # ------------------------
    # Task Methods
    # ------------------------
    def add_task(self, task: 'Task', assigned_by: 'User') -> None:
        if assigned_by != self.manager and "assign_tasks" not in assigned_by.get_role_permissions():
            raise PermissionError(f"{assigned_by.name} cannot assign tasks to this project")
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
        if uploaded_by != self.manager and "upload_document" not in uploaded_by.get_role_permissions():
            raise PermissionError(f"{uploaded_by.name} cannot upload documents for this project")
        self.documents.append(doc)
        print(f"Document '{doc.name}' added to project '{self.name}' by {uploaded_by.name}")

    # ------------------------
    # User Assignment
    # ------------------------
    def assign_user(self, user: 'User', assigned_by: 'User') -> None:
        if assigned_by != self.manager and "manage_projects" not in assigned_by.get_role_permissions():
            raise PermissionError(f"{assigned_by.name} cannot assign users to this project")
        if user not in self.assigned_users:
            self.assigned_users.append(user)
            print(f"User '{user.name}' assigned to project '{self.name}' by {assigned_by.name}")

    # ------------------------
    # Representation
    # ------------------------
    def __repr__(self):
        return (f"<Project {self.project_id}: {self.name}, Manager={self.manager.name}, "
                f"Status={self.status}, Progress={self.calculate_progress():.1f}%>")