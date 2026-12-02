class CategoryManager:
    def __init__(self):
        self.expenses = {}

    def add_expense(self, category, expense, cost):
        if category not in self.expenses:
            self.expenses[category] = {}

        if expense in self.expenses[category]:
            self.expenses[category][expense] = round(
                self.expenses[category][expense] + cost, 2
            )
        else:
            self.expenses[category][expense] = cost

    def get_expenses(self, category):
        return self.expenses.get(category, {})

    def clear_expenses(self):
        self.expenses.clear()

    def delete_expense(self, category, expense):
        if category in self.expenses:
            if expense in self.expenses[category]:
                del self.expenses[category][expense]

            if not self.expenses[category]:
                del self.expenses[category]

    @staticmethod
    def to_cents(amount):
        parts = str(amount).strip().split('.')
        if len(parts) > 2:
            raise ValueError("Enter a valid dollar amount ex. 5.99")
        whole = parts[0]
        fraction = parts[1] if len(parts) == 2 else ""
        if not (whole + fraction).isdecimal() or len(fraction) > 2:
            raise ValueError("Enter a nonnegative dollar amount with at most two decimal places.")
        dollars = int(whole or "0") * 100
        cents = int(fraction.ljust(2, "0"))
        return dollars + cents