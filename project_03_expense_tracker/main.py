import csv
from datetime import datetime
from pathlib import Path
from collections import defaultdict

CSV_FILE = Path(__file__).with_name("expenses.csv")
DATE_FORMAT = "%Y-%m-%d"
FIELDS = ["date", "category", "description", "amount"]


def ensure_csv_file():
    """Create the CSV file with a header if it does not exist."""
    if not CSV_FILE.exists():
        with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def get_valid_date():
    """Read and validate a date in YYYY-MM-DD format."""
    while True:
        value = input("Enter date (YYYY-MM-DD): ").strip()
        try:
            datetime.strptime(value, DATE_FORMAT)
            return value
        except ValueError:
            print("Invalid date. Please use YYYY-MM-DD (example: 2026-12-01).")


def get_valid_amount():
    """Read and validate a positive expense amount."""
    while True:
        value = input("Enter amount (₹): ").strip()
        try:
            amount = float(value)
            if amount <= 0:
                print("Amount must be greater than zero.")
                continue
            return amount
        except ValueError:
            print("Invalid amount. Please enter a number, such as 250 or 99.50.")


def add_expense():
    """Collect expense details and append one record to the CSV file."""
    print("\n--- Add Expense ---")
    date = get_valid_date()
    category = input("Enter category (e.g. Food, Travel, Bills): ").strip()
    while not category:
        print("Category cannot be empty.")
        category = input("Enter category: ").strip()

    description = input("Enter description: ").strip()
    while not description:
        print("Description cannot be empty.")
        description = input("Enter description: ").strip()

    amount = get_valid_amount()

    ensure_csv_file()
    with CSV_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writerow({
            "date": date,
            "category": category.title(),
            "description": description,
            "amount": f"{amount:.2f}"
        })

    print("Expense saved successfully!")


def load_expenses():
    """Load valid expense rows from the CSV file."""
    ensure_csv_file()
    expenses = []

    try:
        with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row_number, row in enumerate(reader, start=2):
                try:
                    date = datetime.strptime(row["date"], DATE_FORMAT).date()
                    category = row["category"].strip()
                    description = row["description"].strip()
                    amount = float(row["amount"])

                    if not category or not description or amount <= 0:
                        raise ValueError("Missing text or non-positive amount")

                    expenses.append({
                        "date": date,
                        "category": category,
                        "description": description,
                        "amount": amount
                    })
                except (ValueError, TypeError, KeyError):
                    print(f"Warning: Skipping invalid row {row_number} in expenses.csv.")
    except OSError as error:
        print(f"Could not read expenses.csv: {error}")

    return expenses


def display_expenses(expenses):
    """Display a list of expenses in a readable table."""
    if not expenses:
        print("No expenses found.")
        return

    print("\n{:<12} {:<15} {:<25} {:>12}".format(
        "Date", "Category", "Description", "Amount (₹)"
    ))
    print("-" * 68)
    for expense in expenses:
        print("{:<12} {:<15} {:<25} {:>12.2f}".format(
            expense["date"].isoformat(),
            expense["category"][:15],
            expense["description"][:25],
            expense["amount"]
        ))
    print("-" * 68)
    print(f"Total: ₹{sum(item['amount'] for item in expenses):.2f}")


def view_expenses():
    """Show all saved expenses."""
    print("\n--- All Expenses ---")
    display_expenses(load_expenses())


def filter_expenses():
    """Filter expenses by category."""
    print("\n--- Filter Expenses ---")
    category = input("Enter category to filter: ").strip().casefold()
    if not category:
        print("Category cannot be empty.")
        return

    matches = [
        expense for expense in load_expenses()
        if expense["category"].casefold() == category
    ]
    display_expenses(matches)


def category_summary():
    """Calculate and display total spending per category."""
    print("\n--- Category Summary ---")
    expenses = load_expenses()

    if not expenses:
        print("No expenses available for summary.")
        return

    totals = defaultdict(float)
    for expense in expenses:
        totals[expense["category"]] += expense["amount"]

    print("\n{:<20} {:>15}".format("Category", "Total (₹)"))
    print("-" * 37)
    for category, total in sorted(totals.items(), key=lambda item: item[1], reverse=True):
        print("{:<20} {:>15.2f}".format(category[:20], total))
    print("-" * 37)
    print(f"{'Grand Total':<20} {sum(totals.values()):>15.2f}")


def main():
    """Run the expense tracker menu until the user exits."""
    ensure_csv_file()

    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter by Category")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            filter_expenses()
        elif choice == "4":
            category_summary()
        elif choice == "5":
            print("Your expenses are saved in expenses.csv. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
