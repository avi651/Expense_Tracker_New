from services.expense_service import ExpenseService
from repository.expense_repository import ExpenseRepository
from database.db import init_db
from datetime import datetime


# 🔥 Helper functions (IMPORTANT)
def get_valid_float(prompt):
    while True:
        value = input(prompt).strip()

        if not value:
            print("❌ Value cannot be empty")
            continue

        try:
            return float(value)
        except ValueError:
            print("❌ Please enter a valid number")


def get_valid_string(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("❌ Cannot be empty")


def main():
    init_db()

    service = ExpenseService(ExpenseRepository())

    while True:
        print("\n==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Check Budget")
        print("4. Exit")

        choice = input("Choose: ").strip()

        if choice == "1":
            try:
                amount = get_valid_float("Amount: ")
                category = get_valid_string("Category: ")
                description = input("Description: ").strip()
                date = datetime.now().strftime("%Y-%m-%d")

                service.add_expense(amount, category, description, date)
                print("✅ Expense Added")

            except Exception as e:
                print(f"❌ {e}")

        elif choice == "2":
            expenses = service.get_expenses()

            if not expenses:
                print("No expenses found")
            else:
                for e in expenses:
                    print(e)

        elif choice == "3":
            try:
                budget = get_valid_float("Enter monthly budget: ")
                remaining = service.check_budget(budget)

                print(f"Remaining Budget: ₹{remaining}")

                if remaining < 0:
                    print("⚠️ Budget exceeded!")

            except Exception as e:
                print(f"❌ {e}")

        elif choice == "4":
            print("Bye 👋")
            break

        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    main()
