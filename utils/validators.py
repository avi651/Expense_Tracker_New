def validate_amount(amount: float):
    if amount <= 0:
        raise ValueError("Amount must be positive")


def validate_category(category: str):
    if not category.strip():
        raise ValueError("Category cannot be empty")
