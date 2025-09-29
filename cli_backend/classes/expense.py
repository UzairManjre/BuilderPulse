from datetime import date
from .Projects import Project

class Expense:
    def __init__(self, expense_id: int, project: Project, amount: float, description: str, expense_date: date):
        self.expense_id = expense_id
        self.project = project
        self.amount = amount
        self.description = description
        self.expense_date = expense_date
        print(f"Expense of {self.amount} for {self.project.name} recorded.")