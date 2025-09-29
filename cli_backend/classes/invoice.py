from datetime import date
from .Projects import Project
from .User import Client

class Invoice:
    def __init__(self, invoice_id: int, project: Project, client: Client, amount: float, invoice_date: date):
        self.invoice_id = invoice_id
        self.project = project
        self.client = client
        self.amount = amount
        self.invoice_date = invoice_date
        print(f"Invoice of {self.amount} for {self.project.name} created.")