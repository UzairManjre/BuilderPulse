# Entry point CLI menu for BuilderPulse


from classes.User import Admin, ProjectManager, SiteEngineer, Client
from classes.Projects import Project
from classes.task import Task
from classes.document import Document
from classes.analytics import Analytics
from classes.expense import Expense
from classes.invoice import Invoice
from classes.Inventory import Vendor, Material
from datetime import date


def init_dummy_data():
    admin = Admin(1, "Alice", "alice@erp.com", "adminpass")
    pm = ProjectManager(2, "Bob", "bob@erp.com", "pmpass")
    eng = SiteEngineer(3, "Charlie", "charlie@erp.com", "engpass")
    client = Client(4, "Diana", "diana@erp.com", "clientpass")
    project_data = {
        'project_id': 101,
        'name': 'Skyline Tower',
        'start_date': date(2025, 10, 1),
        'end_date': date(2026, 3, 31),
        'budget': 5000000,
        'manager': pm
    }
    project = admin.create_project(project_data)
    task = Task(201, "Lay Foundation", eng, pm, "Complete base structure", start_date=date(2025, 10, 2), end_date=date(2025, 11, 15))
    project.add_task(task, pm)
    doc = Document(301, "Blueprint v1", "Blueprint", date(2025, 10, 1), "blueprint_v1.pdf", pm)
    project.add_document(doc, pm)
    # Dummy vendor/material
    vendor = Vendor(1, "SteelCo", "steelco@email.com")
    material = Material(1, "Steel Rods", 1000, "kg", vendor)
    # Dummy invoice/expense
    invoice = Invoice(1, project, client, 100000, date(2025, 11, 1))
    expense = Expense(1, project, 50000, "Initial groundwork", date(2025, 10, 5))
    return admin, pm, eng, client, project, task, doc, vendor, material, invoice, expense

def admin_menu(admin, project, pm, eng, client):
    while True:
        print("\n[Admin Menu]")
        print("1. Create Project")
        print("2. Assign User to Project")
        print("3. Generate Financial Report")
        print("4. Manage Clients")
        print("5. Analytics Report")
        print("6. Add Expense")
        print("7. Create Invoice")
        print("8. Logout")
        choice = input("Select option: ")
        if choice == '1':
            name = input("Project name: ")
            project_data = {
                'project_id': 999,
                'name': name,
                'start_date': date(2025, 10, 1),
                'end_date': date(2026, 3, 31),
                'budget': 1000000,
                'manager': pm
            }
            p = admin.create_project(project_data)
            print(f"Created: {p}")
        elif choice == '2':
            admin.assign_user_to_project(eng, project)
        elif choice == '3':
            report = admin.generate_financial_report(project)
            print(report)
        elif choice == '4':
            admin.manage_clients(client)
        elif choice == '5':
            print("--- Analytics ---")
            Analytics.generate_progress_report(project)
            Analytics.predict_budget_overrun(project)
            Analytics.predict_timeline_delay(project)
        elif choice == '6':
            amount = float(input("Expense amount: "))
            desc = input("Description: ")
            Expense(99, project, amount, desc, date.today())
        elif choice == '7':
            amt = float(input("Invoice amount: "))
            Invoice(99, project, client, amt, date.today())
        elif choice == '8':
            break
        else:
            print("Invalid option.")

def pm_menu(pm, project, eng):
    while True:
        print("\n[Project Manager Menu]")
        print("1. Assign Task to Engineer")
        print("2. Upload Document")
        print("3. Monitor Budget")
        print("4. View Inventory")
        print("5. Logout")
        choice = input("Select option: ")
        if choice == '1':
            t = Task(202, "Build Walls", eng, pm, "Walls phase", start_date=date(2025, 11, 16), end_date=date(2025, 12, 31))
            project.add_task(t, pm)
        elif choice == '2':
            d = Document(302, "Permit v1", "Permit", date(2025, 10, 5), "permit_v1.pdf", pm)
            project.add_document(d, pm)
        elif choice == '3':
            print(pm.monitor_budget(project))
        elif choice == '4':
            print("--- Inventory ---")
            vendor = Vendor(2, "CementCo", "cement@email.com")
            material = Material(2, "Cement Bags", 500, "bags", vendor)
            print(f"Vendor: {vendor.name}, Material: {material.name}, Qty: {material.quantity_available} {material.unit}")
        elif choice == '5':
            break
        else:
            print("Invalid option.")

def engineer_menu(eng, task, project):
    while True:
        print("\n[Site Engineer Menu]")
        print("1. Update Task Status")
        print("2. Upload Progress Photo")
        print("3. Logout")
        choice = input("Select option: ")
        if choice == '1':
            status = input("Enter new status (Pending/InProgress/Completed): ")
            eng.update_task_status(task, status)
        elif choice == '2':
            photo = input("Enter photo filename: ")
            phase = input("Enter phase: ")
            eng.upload_progress(photo, project, phase)
        elif choice == '3':
            break
        else:
            print("Invalid option.")

def client_menu(client, project):
    while True:
        print("\n[Client Menu]")
        print("1. View Project Status")
        print("2. Download Report")
        print("3. Send Feedback")
        print("4. Logout")
        choice = input("Select option: ")
        if choice == '1':
            progress = client.view_project_status(project)
            print(progress)
        elif choice == '2':
            report = client.download_report(project)
            print(report)
        elif choice == '3':
            msg = input("Enter feedback: ")
            client.send_feedback(project, msg)
        elif choice == '4':
            break
        else:
            print("Invalid option.")

def main_menu():
    admin, pm, eng, client, project, task, doc, vendor, material, invoice, expense = init_dummy_data()
    while True:
        print("\n--- BuilderPulse CLI ---")
        print("1. Admin")
        print("2. Project Manager")
        print("3. Site Engineer")
        print("4. Client")
        print("5. Exit")
        role = input("Select your role: ")
        if role == '1':
            admin_menu(admin, project, pm, eng, client)
        elif role == '2':
            pm_menu(pm, project, eng)
        elif role == '3':
            engineer_menu(eng, task, project)
        elif role == '4':
            client_menu(client, project)
        elif role == '5':
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    print("Welcome to BuilderPulse CLI!")
    main_menu()
