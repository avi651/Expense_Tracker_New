from database.db import get_connection
from models.expense import Expense


class ExpenseRepository:
    def add(self, expense: Expense):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO expenses (amount, category, description, date) VALUES (?, ?, ?, ?)",
            (expense.amount, expense.category, expense.description, expense.date),
        )

        conn.commit()
        conn.close()

    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT amount, category, description, date FROM expenses")
        rows = cursor.fetchall()

        conn.close()

        return [Expense(*row) for row in rows]
