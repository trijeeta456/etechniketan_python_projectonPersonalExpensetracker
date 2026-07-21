from datetime import datetime

DATE_FORMAT = "%d-%m-%Y"


def get_amount():
    while True:
        try:
            amount = float(input("Enter Expense Amount: "))

            if amount <= 0:
                print("Amount must be greater than 0.")
            else:
                return amount

        except ValueError:
            print("Invalid amount. Please enter a number.")


def get_date():
    while True:
        date = input("Enter Expense Date (DD-MM-YYYY) or press Enter for today: ").strip()

        if date == "":
            today = datetime.now().strftime(DATE_FORMAT)
            print(f"Today's date added: {today}")
            return today

        try:
            datetime.strptime(date, DATE_FORMAT)
            return date

        except ValueError:
            print("Invalid date. Please use DD-MM-YYYY format.")


def get_id():
    while True:
        try:
            expense_id = int(input("Enter Expense ID: "))

            if expense_id <= 0:
                print("ID must be greater than 0.")
            else:
                return expense_id

        except ValueError:
            print("Invalid ID. Please enter a whole number.")