from services.expense_service import ExpenseService
from repository.expense_repository import ExpenseRepository
from database.db import init_db
from datetime import datetime


def main():
    init_db()

    service = ExpenseService(ExpenseRepository())

    while True:
        print("\n1. Add Expense")
        print("2. View Expenses")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            try:
                amount = float(input("Amount: "))
                category = input("Category: ")
                description = input("Description: ")
                date = datetime.now().strftime("%Y-%m-%d")

                service.add_expense(amount, category, description, date)
                print("✅ Added")

            except Exception as e:
                print(f"❌ {e}")

        elif choice == "2":
            expenses = service.get_expenses()
            for e in expenses:
                print(e)

        elif choice == "3":
            break


if __name__ == "__main__":
    main()
