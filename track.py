import json
import os
expense= []

def load_expenses():
    if os.path.exists("expenses.json"):

        try:
            with open("expenses.json","r")as file:
                data = json.load(file)
                if isinstance(data,list):
                  return data

            print("Invalid file format. Starting fresh.")
            return []

        except (json.JSONDecodeError,OSError):
             print("Error reading file. Starting with empty expenses.")
             return []

    return []

def save_expenses(expenses):
    try:
        with open("expenses.json","w") as file:
            json.dump(expenses,file,indent=4)

    except OSError:
        print("Unable to save expenses!")


def add_expenses(expenses):

    name=input("Enter expense name: ").strip()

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
        return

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

    if not expenses:
        print("\n\nNo expenses found!")
        return

    print("========== All Expenses ==========")

    for expense in expenses:

        print("Name: ",expense["name"])
        print("Amount: ",expense["amount"])
        print("Category: ",expense["category"])
    
        print("-------------------------------")


def total_expenses(expenses):

    total=0

    for expense in expenses:
        total+=expense["amount"]

    print("Total Expenses: Rs",total)



def main():

    expenses =load_expenses()

    while True:
        print("\n========= Expense Tracker =========")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total Expenses")
        print("4. Exit")

        choice = input("Enter your choice 1-4: ")
                
        if choice == "1":
           add_expenses(expenses)
    
        elif choice == "2":
           view_expenses(expenses)

        elif choice == "3":
            total_expenses(expenses)

        elif choice == "4":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice! Please select 1-4.")  

main()