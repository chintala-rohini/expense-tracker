import csv
import os
from datetime import date

FILE = "expenses.csv"

if not os.path.exists(FILE):
    with open(FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "Category", "Amount", "Note"])

def add_expense():
    category = input("Category (Food/Travel/Shopping/Other): ")
    amount = float(input("Amount: "))
    note = input("Note: ")
    with open(FILE, 'a', newline='') as f:
        writer = csv.writer(f)
        writer.writerow([date.today(), category, amount, note])
    print("Expense Added Successfully!")

def view_expenses():
    total = 0
    with open(FILE, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(row)
            total += float(row['Amount'])
    print(f"\nTotal Spent: Rs.{total}")

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Exit")
    choice = input("Choose: ")
    if choice == '1':
        add_expense()
    elif choice == '2':
        view_expenses()
    elif choice == '3':
        break
