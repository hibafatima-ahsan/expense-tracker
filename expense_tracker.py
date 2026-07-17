import json

FILE_NAME = "expenses.json"


# -----------------------------
# Load Expenses
# -----------------------------
def load_expenses():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


# -----------------------------
# Save Expenses
# -----------------------------
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# -----------------------------
# Add Expense
# -----------------------------
def add_expense():
    expenses = load_expenses()

    date = input("Enter Date (YYYY-MM-DD): ")
    category = input("Enter Category: ")
    description = input("Enter Description: ")

    while True:
        try:
            amount = float(input("Enter Amount: "))
            break
        except ValueError:
            print("Invalid amount!")

    expense = {
        "date": date,
        "category": category,
        "description": description,
        "amount": amount
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("\nExpense Added Successfully!\n")


# -----------------------------
# View Expenses
# -----------------------------
def view_expenses():
    expenses = load_expenses()

    if not expenses:
        print("\nNo expenses found.\n")
        return

    print("\nExpense List\n")

    total = 0

    for i, expense in enumerate(expenses, start=1):
        print(f"{i}. Date : {expense['date']}")
        print(f"   Category : {expense['category']}")
        print(f"   Description : {expense['description']}")
        print(f"   Amount : ${expense['amount']}")
        print("------------------------------")

        total += expense["amount"]

    print(f"Total Expenses = ${total}\n")


# -----------------------------
# Search by Category
# -----------------------------
def search_category():
    expenses = load_expenses()

    category = input("Enter Category: ").lower()

    found = False

    for expense in expenses:
        if expense["category"].lower() == category:
            print(expense)
            found = True

    if not found:
        print("No record found.")


# -----------------------------
# Delete Expense
# -----------------------------
def delete_expense():
    expenses = load_expenses()

    if not expenses:
        print("No expenses available.")
        return

    view_expenses()

    try:
        index = int(input("Enter expense number to delete: ")) - 1

        if 0 <= index < len(expenses):
            expenses.pop(index)
            save_expenses(expenses)
            print("Expense Deleted Successfully!")
        else:
            print("Invalid choice.")

    except ValueError:
        print("Invalid input.")


# -----------------------------
# Total Spending
# -----------------------------
def total_spending():
    expenses = load_expenses()

    total = sum(expense["amount"] for expense in expenses)

    print(f"\nTotal Spending = ${total}\n")


# -----------------------------
# Main Menu
# -----------------------------
def menu():
    while True:

        print("\n========== Expense Tracker ==========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search by Category")
        print("4. Delete Expense")
        print("5. Total Spending")
        print("6. Exit")

        choice = input("Enter Choice: ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            search_category()

        elif choice == "4":
            delete_expense()

        elif choice == "5":
            total_spending()

        elif choice == "6":
            print("Thank you!")
            break

        else:
            print("Invalid Choice")


menu()