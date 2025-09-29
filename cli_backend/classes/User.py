from abc import ABC, abstractmethod
from typing import List, Dict
from datetime import date
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from .task import Task
    from .Projects import Project
    from .document import Document


class User(ABC):
    # --- Getters and Setters ---
    @property
    def id(self):
        return self.user_id

    @id.setter
    def id(self, value):
        self.user_id = value

    @property
    def get_name(self):
        return self.name

    @get_name.setter
    def set_name(self, value):
        self.name = value

    @property
    def get_email(self):
        return self.email

    @get_email.setter
    def set_email(self, value):
        self.email = value

    @property
    def get_password(self):
        return self.password

    @get_password.setter
    def set_password(self, value):
        self.password = value

    @property
    def get_role(self):
        return self.role

    @get_role.setter
    def set_role(self, value):
        self.role = value

    @property
    def is_logged_in(self):
        return self.logged_in

    @is_logged_in.setter
    def is_logged_in(self, value):
        self.logged_in = value

    def __init__(self, user_id: int, name: str, email: str, password: str, role: str):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.password = password  # plain for now
        self.role = role
        self.logged_in = False

    # ---- Core Methods ----
    def login(self, email: str, password: str) -> bool:
        if self.email == email and self.password == password:
            self.logged_in = True
            print(f"{self.name} logged in successfully.")
            return True
        print("Login failed.")
        return False

    def logout(self) -> None:
        self.logged_in = False
        print(f"{self.name} logged out.")

    def update_profile(self, data: Dict) -> None:
        for key, value in data.items():
            if hasattr(self, key):
                setattr(self, key, value)
        print(f"{self.name}'s profile updated.")

    @abstractmethod
    def get_role_permissions(self) -> List[str]:
        pass


# ========================
# Concrete User Classes
# ========================

class Admin(User):
    def __init__(self, user_id, name, email, password):
        super().__init__(user_id, name, email, password, role="Admin")
        self.managed_projects = []

    def get_role_permissions(self):
        return ["manage_projects", "manage_finances", "manage_clients", "create_users"]

    # Role-specific methods
    def create_project(self, project_data: dict):
        from .Projects import Project
        project = Project(**project_data)
        self.managed_projects.append(project)
        print(f"[Admin] Created project: {project.name}")
        return project

    def assign_user_to_project(self, user, project):
        project.assign_user(user, self)
        print(f"[Admin] Assigned {user.name} to project {project.name}")

    def generate_financial_report(self, project):
        report = {
            "project": project.name,
            "manager": project.manager.name,
            "status": project.status,
            "budget_total": project.budget,
            "budget_used": project.current_expense,
            "budget_remaining": project.budget - project.current_expense,
            "progress_percent": project.calculate_progress(),
            "tasks_total": len(project.tasks),
            "tasks_completed": sum(1 for t in project.tasks if getattr(t, 'status', None) == "Completed"),
            "tasks_pending": sum(1 for t in project.tasks if getattr(t, 'status', None) != "Completed"),
            "documents": [d.name for d in getattr(project, 'documents', [])],
            "assigned_users": [u.name for u in getattr(project, 'assigned_users', [])],
            "report_generated_on": date.today().isoformat(),
        }
        print(f"[Admin] Generated financial report for {project.name}")
        for k, v in report.items():
            print(f"  {k}: {v}")
        return report

    def manage_clients(self, action: str, client: 'Client' = None, data: dict = None):
            """
            Manage clients: add, update, remove, or view
            action: 'add', 'update', 'remove', 'view'
            """
            if action == "add" and client:
                self.clients.append(client)
                print(f"[Admin] Added client {client.name}")

            elif action == "update" and client and data:
                client.update_profile(data)
                print(f"[Admin] Updated client {client.name}")

            elif action == "remove" and client:
                if client in self.clients:
                    self.clients.remove(client)
                    print(f"[Admin] Removed client {client.name}")
                else:
                    print(f"[Admin] Client {client.name} not found")

            elif action == "view":
                print("--- Clients ---")
                for c in self.clients:
                    projects = [p.name for p in getattr(c, 'projects', [])]
                    print(f"{c.name} | Email: {c.email} | Projects: {projects}")
            else:
                print("Invalid action or missing parameters")


class ProjectManager(User):
    def __init__(self, user_id, name, email, password):
        super().__init__(user_id, name, email, password, role="ProjectManager")

    def get_role_permissions(self):
        return ["view_projects", "assign_tasks", "update_status", "monitor_budget"]

    # Role-specific methods
    def assign_task(self, task, user):
        task.reassign(user, self)
        print(f"[PM] Assigned task '{task.title}' to {user.name}")

    def update_project_status(self, project, progress: float):
        project.update_status("InProgress" if progress < 100 else "Completed")
        print(f"[PM] Updated project {project.name} progress to {progress}%")

    def monitor_budget(self, project):
        return {"project": project.name, "budget_used": project.current_expense, "budget_total": project.budget}

    def upload_document(self, doc, project):
        project.add_document(doc)
        print(f"[PM] Uploaded {doc.name} to project {project.name}")


class SiteEngineer(User):
    def __init__(self, user_id, name, email, password):
        super().__init__(user_id, name, email, password, role="SiteEngineer")

    def get_role_permissions(self):
        return ["log_attendance", "upload_progress", "update_tasks"]

    # Role-specific methods
    def log_attendance(self, hours: float):
        print(f"[Engineer] Logged {hours} hours.")

    def upload_progress(self, photo: str, project, phase: str):
        print(f"[Engineer] Uploaded {photo} for {project.name} (phase: {phase})")

    def update_task_status(self, task, status: str):
        task.update_status(status)
        print(f"[Engineer] Updated task '{task.title}' to {status}")

    def request_material(self, material_id: int, quantity: float):
        print(f"[Engineer] Requested {quantity} of material {material_id}")


class Client(User):
    def __init__(self, user_id, name, email, password):
        super().__init__(user_id, name, email, password, role="Client")

    def get_role_permissions(self):
        return ["view_progress", "download_reports", "send_feedback"]

    # Role-specific methods
    def view_project_status(self, project):
        progress = project.calculate_progress()
        return {"project": project.name, "progress": f"{progress:.1f}%", "status": project.status}

    def download_report(self, project):
        print(f"[Client] Downloaded report for {project.name}")
        return {"project": project.name, "report": "PDF Generated"}

    def send_feedback(self, project, message: str):
        print(f"[Client] Feedback for {project.name}: {message}")
