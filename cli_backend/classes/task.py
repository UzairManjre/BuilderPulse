# Fixed imports for circular dependency using local imports and TYPE_CHECKING
from datetime import date
import os
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .User import User, Admin, ProjectManager, SiteEngineer


class Task:
    VALID_STATUSES = ["Pending", "InProgress", "Completed"]

    def __init__(
        self,
        task_id: int,
        title: str,
        assigned_to: 'SiteEngineer',
        assigned_by: 'User',
        description: str = "",
        status: str = "Pending",
        start_date: date = None,
        end_date: date = None,
    ):
        # Local imports to avoid circular import issues
        from .User import SiteEngineer, Admin, ProjectManager

        ALLOWED_ASSIGNERS = (Admin, ProjectManager, SiteEngineer)

        if not isinstance(assigned_to, SiteEngineer):
            raise TypeError("Task must be assigned to a SiteEngineer")
        if not isinstance(assigned_by, ALLOWED_ASSIGNERS):
            raise PermissionError("Task can only be assigned by Admin, ProjectManager, or SiteEngineer")
        if status not in self.VALID_STATUSES:
            raise ValueError(f"Status must be one of {self.VALID_STATUSES}")

        self.task_id = task_id
        self.title = title
        self.description = description
        self.assigned_to = assigned_to
        self.assigned_by = assigned_by
        self.status = status
        self.start_date = start_date
        self.end_date = end_date
        self.progress_log = []

        print(f"Task '{self.title}' assigned to {self.assigned_to.name} by {self.assigned_by.name}")

    def update_status(self, status: str) -> None:
        if status not in self.VALID_STATUSES:
            raise ValueError(f"Invalid status. Must be {self.VALID_STATUSES}")
        self.status = status
        print(f"✅ Task '{self.title}' status updated to {self.status}")

    def reassign(self, user: 'SiteEngineer', assigned_by: 'User') -> None:
        from .User import SiteEngineer, Admin, ProjectManager

        ALLOWED_ASSIGNERS = (Admin, ProjectManager, SiteEngineer)

        if not isinstance(user, SiteEngineer):
            raise TypeError("Task can only be reassigned to a SiteEngineer")
        if not isinstance(assigned_by, ALLOWED_ASSIGNERS):
            raise PermissionError("Task can only be reassigned by Admin, ProjectManager, or SiteEngineer")
        self.assigned_to = user
        self.assigned_by = assigned_by
        print(f"🔄 Task '{self.title}' reassigned to {self.assigned_to.name} by {self.assigned_by.name}")

    def log_progress(self, photo: str, note: str = "") -> None:
        if not os.path.exists(photo):
            print(f"⚠️ File {photo} not found, logging as reference only.")
        self.progress_log.append({"photo": photo, "note": note})
        print(f"📸 Progress logged for Task '{self.title}' -> {photo} {f'Note: {note}' if note else ''}")

    def __repr__(self):
        return (f"<Task {self.task_id}: {self.title}, Status={self.status}, "
                f"AssignedTo={self.assigned_to.name}, AssignedBy={self.assigned_by.name}>")
