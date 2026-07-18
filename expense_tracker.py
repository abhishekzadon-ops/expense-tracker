"""
Expense Tracker — a simple command-line app to log and review daily expenses.
Built with core Python: functions, loops, file handling, and JSON for storage.
"""

import json
import os
from datetime import date

DATA_FILE = "expenses.json"


def load_expenses():
    """Load saved expenses from the JSON file, or start with an empty list."""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return []


def save_expenses(expenses):
    """Save the current list of expenses back to the JSON file."""
    with open(DATA_FILE, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(expenses):
    """Ask the user for expense details and add it to the list."""
    category = input("Category (e.g. Food, Travel, Books): ").strip()
    try:
        amount = float(input("Amount (₹): ").strip())
    except ValueError:
        print("Please enter a valid number for amount.\n")
        return

    note = input("Note (optional): ").strip()

    expense = {
        "date": str(date.today()),
        "category": category,
        "amount": amount,
        "note": note
    }
    expenses.append(expense)
    save_expenses(expenses)
    print(f"Added ₹{amount:.2f} under '{category}'.\n")


def view_expenses(expenses):
    """Print all recorded expenses in a readable format."""
    if not expenses:
        print("No expenses recorded yet.\n")
        return

    print("\n--- All Expenses ---")
    for i, exp in enumerate(expenses, start=1):
        note_part = f" ({exp['note']})" if exp["note"] else ""
        print(f"{i}. [{exp['date']}] {exp['category']}: ₹{exp['amount']:.2f}{note_part}")
    print()


def show_summary(expenses):
    """Show total spend and a category-wise breakdown."""
    if not expenses:
        print("No expenses recorded yet.\n")
        return

    total = sum(exp["amount"] for exp in expenses)
    by_category = {}
    for exp in expenses:
        by_category[exp["category"]] = by_category.get(exp["category"], 0) + exp["amount"]

    print(f"\n--- Summary ---")
    print(f"Total spent: ₹{total:.2f}")
    for category, amt in sorted(by_category.items(), key=lambda x: -x[1]):
        percent = (amt / total) * 100
        print(f"  {category}: ₹{amt:.2f} ({percent:.1f}%)")
    print()


def main():
    expenses = load_expenses()

    menu = """
Expense Tracker
1. Add expense
2. View all expenses
3. Show summary
4. Exit
"""
    while True:
        print(menu)
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            show_summary(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please enter 1-4.\n")


if __name__ == "__main__":
    main()
