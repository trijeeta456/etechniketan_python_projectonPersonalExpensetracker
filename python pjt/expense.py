class Expense:
    def __init__(self, expense_id, title, amount, category, date):
        self.id = expense_id
        self.title = title
        self.amount = amount
        self.category = category
        self.date = date

    def to_list(self):
        return [
            self.id,
            self.title,
            self.amount,
            self.category,
            self.date
        ]

    def __str__(self):
        return f"{self.id} | {self.title} | ₹{self.amount:.2f} | {self.category} | {self.date}"