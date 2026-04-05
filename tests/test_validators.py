import pytest  # type: ignore
from services.expense_service import ExpenseService


class FakeRepo:
    def __init__(self):
        self.data = []

    def add(self, expense):
        self.data.append(expense)

    def get_all(self):
        return self.data


def test_add_expense_success():
    repo = FakeRepo()
    service = ExpenseService(repo)

    service.add_expense(100, "Food", "Lunch", "2026-04-05")

    assert len(repo.data) == 1


def test_add_expense_invalid_amount():
    repo = FakeRepo()
    service = ExpenseService(repo)

    with pytest.raises(ValueError):
        service.add_expense(-100, "Food", "Lunch", "2026-04-05")


def test_get_expenses():
    repo = FakeRepo()
    service = ExpenseService(repo)

    service.add_expense(100, "Food", "Lunch", "2026-04-05")

    expenses = service.get_expenses()

    assert len(expenses) == 1
