import csv
import os
from expense import Expense

CSV_FILE = "expenses.csv"
HEADERS = ["id", "title", "amount", "category", "date"]


def load_expenses():
    expenses = []

    if not os.path.exists(CSV_FILE):
        try:
            with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow(HEADERS)
        except OSError:
            print("Error creating file.")
        return expenses

    try:
        with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                try:
                    expense = Expense(
                        int(row["id"]),
                        row["title"],
                        float(row["amount"]),
                        row["category"],
                        row["date"]
                    )
                    expenses.append(expense)
                except (ValueError, KeyError):
                    print("Skipping invalid record.")

    except FileNotFoundError:
        print("File not found.")
    except OSError:
        print("Error reading file.")

    return expenses


def save_expenses(expenses):
    try:
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(HEADERS)

            for expense in expenses:
                writer.writerow(expense.to_list())

    except OSError:
        print("Error saving file.") 