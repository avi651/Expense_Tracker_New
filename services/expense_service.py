from models.expense import Expense
from utils.validators import validate_amount, validate_category


class ExpenseService:
    def __init__(self, repo):
        self.repo = repo

    def add_expense(self, amount, category, description, date):
        validate_amount(amount)
        validate_category(category)

        expense = Expense(amount, category, description, date)
        self.repo.add(expense)

    def get_expenses(self):
        return self.repo.get_all()

    def get_total_expense(self):
        expenses = self.repo.get_all()
        return sum(e.amount for e in expenses)

    def check_budget(self, budget):
        total = self.get_total_expense()
        return budget - total
