import json
import os
expense= []

def load_expenses():
    if os.path.existd("expenses.json"):

        try:
            with open("expenses.json","r")as file:
                return json.load(file)
       except (json.JSONDecodeError,OSError):
        print("Error reading file. Starting with empty expenses.")
        return []

return []

def save_expenses(expenses):
    try:
        with open("expenses.json","w") as file:
            json.dumb(expenses,file,indent=4)

    except OSError:
        print("Unable to save expenses!")


def add_expenses(expenses):

    name=input("Enter expense name").strip()

    if not name:
        print("Enter name cannot be empty!")

        return

    try:
        amount=float(input("Enter amount: "))

        if amount <= 0:
            print("Amount must be greater then 0!")
            return

    except ValueError:
        print("Invalid amount! Please enter a number")

    category=input("Enter category: ").strip()

    if not category:
        print("Category cannot be empty!")
        return

    expense = {
        "name": name,
        "amount":amount,
        "category":category
    }

    expenses.append(expense)

    save_expenses(expenses)

    print("Expense added successfullly!")


def view_expenses(expenses):
    
    