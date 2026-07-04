# creating a budget tracker app that allows users to input their expenses and visualize them using a pie chart
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from datetime import datetime 
expenses = []
def add_expense():
    try:
        amount = float(input("Enter the amount of expense: "))
        category = input("Enter the category of expense (e.g. food, transportation, rent, etc): ")
        date = datetime.now().strftime("%Y-%m-%d")
        expense = {"Amount": amount, "Category": category, "Date": date}
        expenses.append(expense)
        return expense
    except ValueError:
        print("Invalid input. Please enter a valid number for the amount")
        return None
def save_to_excel(filename="budget_data.xlsx"):
    ''' save expenses using pandas'''
    if not expenses:
        print("No expenses to save.")
        return
    # creating the data frame from expense list
    df= pd.DataFrame(expenses)
    df.to_excel(filename, index=False, sheet_name="Expenses")
    print(f" 👍Expenses saved to {filename}")

def load_from_excel(filename="budget_data.xlsx"):
    '''load expenses frrom excel file using pandas'''
    try:
        df= pd.read_excel(filename)
        expenses= df.to_dict('records')
        print(f" 👍Expenses loaded from {filename}.Total expenses{len(expenses)}")
        return expenses
    except FileNotFoundError:
        print(f"File {filename} not found.")
def visualize_expenses():
    if not expenses:
        print("No expenses to visualize.")
        return
    category_amounts = {}
    for expense in expenses:
        category = expense["Category"]
        amount = expense["Amount"]
        if category in category_amounts:
            category_amounts[category] += amount
        else:
            category_amounts[category] = amount
    categories = list(category_amounts.keys())
    values = list(category_amounts.values())
    # Pie chart for showing expenses
    plt.figure(figsize=(8,6))
    plt.pie(values, labels=categories, autopct="%1.1f%%", startangle=140)
    plt.title("Expenses by Category")
    plt.axis("equal")
    plt.show()# Menu to interact with user
class salary_expense:
    def __init__(self, salary: float = 0, expenses: float = 0):
        self.salary = salary
        self.expenses = expenses
    def calculate_savings(self):
         savings = self.salary - self.expenses
         return savings
     
     # Main loop for the budget tracker app
while True:
    print("\nBudget tracker menu:")
    print("1. Add expense")
    print("2. Visualize expenses")
    print("3. savings")
    print("4. Exit")
    choice = input("Choose an option (1-4): ")
    if choice == "1":
        add_expense()
    elif choice == "2":
        visualize_expenses()
    elif choice == "3":
        salary = float(input("Enter your salary: "))
        total_expenses = float(input("Enter your total expenses: "))
        tracker = salary_expense(salary, total_expenses)
        print("savings:", tracker.calculate_savings())
    elif choice == "4":
        print("All done!")
        break
    else:
        print("Invalid input! Please choose a valid option (1-4).")
    