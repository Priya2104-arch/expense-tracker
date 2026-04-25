import csv
import os

FILE = "expenses.csv"

# Create file if not exists
if not os.path.exists(FILE):
    with open(FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Amount", "Category", "Description"])


def add_expense():
    amount = input("Enter amount: ")
    category = input("Enter category: ")
    desc = input("Enter description: ")

    with open(FILE, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([amount, category, desc])

    print("✅ Expense added successfully!")


def view_expenses():
    with open(FILE, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)


def total_expense():
    total = 0
    with open(FILE, "r") as file:
        reader = csv.reader(file)
        next(reader)  # skip header
        for row in reader:
            total += float(row[0])

    print(f"💰 Total Expense: {total}")


def main():
    while True:
        print("\n===== Expense Tracker =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Total Expense")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            print("Goodbye 👋")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()