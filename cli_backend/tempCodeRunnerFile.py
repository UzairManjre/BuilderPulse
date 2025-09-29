# Entry point CLI menu for BuilderPulse

from classes.User import Admin, ProjectManager, SiteEngineer, Client
from classes.Projects import Project
from classes.task import Task
from classes.document import Document
from datetime import date

def cli_demo_ver01():
    print("\n--- BuilderPulse CLI Demo v0.1 ---")
    # Create users
    admin = Admin(1, "Alice", "alice@erp.com", "adminpass")
    pm = ProjectManager(2, "Bob", "bob@erp.com", "pmpass")
    eng = SiteEngineer(3, "Charlie", "charlie@erp.com", "engpass")
    client = Client(4, "Diana", "diana@erp.com", "clientpass")

    # Admin creates a project
    project_data = {
        'project_id': 101,
        'name': 'Skyline Tower',
        'start_date': date(2025, 10, 1),
        'end_date': date(2026, 3, 31),
        'budget': 5000000,
        'manager': pm
    }
    project = admin.create_project(project_data)

    # PM assigns a task to Engineer
    task = Task(201, "Lay Foundation", eng, pm, "Complete base structure", start_date=date(2025, 10, 2), end_date=date(2025, 11, 15))
    project.add_task(task, pm)

    # PM uploads a document
    doc = Document(301, "Blueprint v1", "Blueprint", date(2025, 10, 1), "blueprint_v1.pdf", pm)
    project.add_document(doc, pm)

    # Engineer updates task status
    eng.update_task_status(task, "InProgress")
    eng.upload_progress("progress_photo1.jpg", project, "Foundation")
    eng.update_task_status(task, "Completed")

    # Client checks project progress
    progress = client.view_project_status(project)
    print(f"\n[Client] Project Progress: {progress}")
    report = client.download_report(project)
    print(f"[Client] Downloaded Report: {report}")
    client.send_feedback(project, "Great progress so far!")

if __name__ == "__main__":
    print("Welcome to BuilderPulse CLI!")
    cli_demo_ver01()
