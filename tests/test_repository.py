from repository.expense_repository import ExpenseRepository
from models.expense import Expense
from database.db import init_db


def test_repository_add_and_get():
    init_db()
    repo = ExpenseRepository()

    expense = Expense(100, "Food", "Lunch", "2026-04-05")
    repo.add(expense)

    data = repo.get_all()

    assert len(data) >= 1
