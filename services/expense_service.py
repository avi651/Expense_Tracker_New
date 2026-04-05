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