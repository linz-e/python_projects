import csv
from datetime import datetime
import os

FILENAME = 'expenses.csv'
HEADERS = ['Date', 'Amount', 'Category', 'Note']


def init_file():
    if not os.path.exists(FILENAME):
        with open(FILENAME, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)


def add_expense():
    date = input("Enter date (MM-DD-YYYY) or leave blank for today: ") or datetime.today().strftime('%m-%d-%Y')
    amount = input("Enter amount: ")
    category = input("Enter category (e.g., food, transport): ")
    note = input("Enter a short note: ")

    with open(FILENAME, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([date, amount, category, note])
    print("✅ Expense added.")


def view_expenses():
    with open(FILENAME, newline='') as f:
        reader = csv.reader(f)
        for row in reader:
            print('\t'.join(row))


def main():
    init_file()
    while True:
        print("\nExpense Tracker")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Exit")
        choice = input("Choose an option: ")
        if choice == '1':
            add_expense()
        elif choice == '2':
            view_expenses()
        elif choice == '3':
            print("👋 Goodbye!")
            break
        else:
            print("❌ Invalid choice.")


if __name__ == '__main__':
    main()
