from .Projects import Project
from datetime import date

class Analytics:
    @staticmethod
    def generate_progress_report(project: Project):
        progress = project.calculate_progress() if hasattr(project, 'calculate_progress') else 0.0
        completed = sum(1 for t in getattr(project, 'tasks', []) if getattr(t, 'status', None) == "Completed")
        pending = sum(1 for t in getattr(project, 'tasks', []) if getattr(t, 'status', None) != "Completed")
        report = {
            "project": project.name,
            "manager": project.manager.name,
            "status": project.status,
            "progress_percent": progress,
            "tasks_total": len(getattr(project, 'tasks', [])),
            "tasks_completed": completed,
            "tasks_pending": pending,
            "documents": [d.name for d in getattr(project, 'documents', [])],
            "assigned_users": [u.name for u in getattr(project, 'assigned_users', [])],
            "report_generated_on": date.today().isoformat(),
        }
        print(f"\n📊 Progress Report for '{project.name}':")
        for k, v in report.items():
            print(f"  {k}: {v}")
        return report

    @staticmethod
    def predict_budget_overrun(project: Project):
        budget = getattr(project, 'budget', 0)
        spent = getattr(project, 'current_expense', 0)
        if budget == 0:
            print("No budget set for this project.")
            return 0.0
        spent_ratio = spent / budget
        if spent_ratio > 0.8:
            overrun = 0.1 * budget
            print(f"⚠️ Project '{project.name}' may exceed budget by approx {overrun:.2f} (spent {spent_ratio*100:.1f}% of budget)")
            return overrun
        print(f"✅ Project '{project.name}' budget looks on track ({spent_ratio*100:.1f}% used)")
        return 0.0

    @staticmethod
    def predict_timeline_delay(project: Project):
        total_tasks = len(getattr(project, 'tasks', []))
        if total_tasks == 0:
            print(f"No tasks for project '{project.name}'. Cannot predict delay.")
            return 0
        completed_tasks = sum(1 for t in getattr(project, 'tasks', []) if getattr(t, 'status', None) == "Completed")
        incomplete_ratio = (total_tasks - completed_tasks) / total_tasks
        predicted_delay = int(incomplete_ratio * 30)  # assume max 30 days delay
        if predicted_delay > 0:
            print(f"⚠️ Project '{project.name}' may be delayed by approx {predicted_delay} days")
        else:
            print(f"✅ Project '{project.name}' is on schedule")
        return predicted_delay

    @staticmethod
    def expense_breakdown(project: Project):
        # If project has an 'expenses' attribute (list of Expense objects)
        expenses = getattr(project, 'expenses', [])
        if not expenses:
            print(f"No expenses recorded for project '{project.name}'.")
            return {}
        breakdown = {}
        for exp in expenses:
            cat = getattr(exp, 'category', 'General')
            breakdown[cat] = breakdown.get(cat, 0) + getattr(exp, 'amount', 0)
        print(f"\n💸 Expense Breakdown for '{project.name}':")
        for cat, amt in breakdown.items():
            print(f"  {cat}: {amt}")
        return breakdown