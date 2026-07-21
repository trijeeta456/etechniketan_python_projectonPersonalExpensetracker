from expense import Expense
from validation import get_amount, get_date, get_id
from file_handler import load_expenses, save_expenses


class ExpenseTracker:
    def __init__(self):
        self.expenses = load_expenses()

        if self.expenses:
            self.next_id = max(expense.id for expense in self.expenses) + 1
        else:
            self.next_id = 1

    def add_expense(self):
        print("\nAdd New Expense")

        title = input("Enter Expense Title: ").strip()

        while title == "":
            print("Title cannot be empty.")
            title = input("Enter Expense Title: ").strip()

        amount = get_amount()

        category = input("Enter Expense Category: ").strip()

        if category == "":
            category = "Uncategorized"

        date = get_date()

        expense = Expense(
            self.next_id,
            title,
            amount,
            category,
            date
        )

        self.expenses.append(expense)

        print(f"Expense added successfully. ID: {self.next_id}")

        self.next_id += 1

    def view_expenses(self):
        if not self.expenses:
            print("\nNo expenses found.")
            return

        print("\n---------------------------------------------------------------")
        print(f"{'ID':<5}{'Title':<20}{'Amount':<12}{'Category':<15}{'Date'}")
        print("---------------------------------------------------------------")

        for expense in self.expenses:
            print(
                f"{expense.id:<5}"
                f"{expense.title:<20}"
                f"₹{expense.amount:<11.2f}"
                f"{expense.category:<15}"
                f"{expense.date}"
            )

    def search_expense(self):
        print("\nSearch Expense")

        expense_id = get_id()

        for expense in self.expenses:
            if expense.id == expense_id:
                print("\nExpense Found")
                print(expense)
                return

        print("Expense not found.")

    def update_expense(self):
        print("\nUpdate Expense")

        expense_id = get_id()

        expense = None

        for item in self.expenses:
            if item.id == expense_id:
                expense = item
                break

        if expense is None:
            print("Expense not found.")
            return

        print("Leave blank if you don't want to change a value.")

        title = input(f"Title ({expense.title}): ").strip()
        if title:
            expense.title = title

        amount = input(f"Amount ({expense.amount}): ").strip()

        if amount != "":
            try:
                amount = float(amount)

                if amount > 0:
                    expense.amount = amount
                else:
                    print("Invalid amount. Old amount kept.")

            except ValueError:
                print("Invalid amount. Old amount kept.")

        category = input(f"Category ({expense.category}): ").strip()

        if category:
            expense.category = category

        date = input(f"Date ({expense.date}): ").strip()

        if date != "":
            from datetime import datetime

            try:
                datetime.strptime(date, "%d-%m-%Y")
                expense.date = date
            except ValueError:
                print("Invalid date. Old date kept.")

        print("Expense updated successfully.")

    def delete_expense(self):
        print("\nDelete Expense")

        expense_id = get_id()

        for expense in self.expenses:
            if expense.id == expense_id:

                choice = input("Delete this expense? (y/n): ").lower()

                if choice == "y":
                    self.expenses.remove(expense)
                    print("Expense deleted.")
                else:
                    print("Cancelled.")

                return

        print("Expense not found.")

    def summary(self):
        if not self.expenses:
            print("\nNo expenses found.")
            return

        total = 0
        categories = {}

        for expense in self.expenses:
            total += expense.amount

            if expense.category in categories:
                categories[expense.category] += expense.amount
            else:
                categories[expense.category] = expense.amount

        print("\n========== Expense Summary ==========")
        print(f"Total Expense : ₹{total:.2f}")
        print(f"Total Records : {len(self.expenses)}")

        print("\nCategory Wise Expense")

        for category, amount in categories.items():
            print(f"{category} : ₹{amount:.2f}")

    def save(self):
        save_expenses(self.expenses)
