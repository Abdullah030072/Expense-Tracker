import pandas as pd
import os
import random
from faker import Faker


class ExpenseTracker:

    def __init__(self):

        self.file_name = "expenses.csv"

        if os.path.exists(self.file_name):
            self.expenses = pd.read_csv(self.file_name)
        else:
            self.expenses = pd.DataFrame(
                columns=["Category", "Amount", "Date"]
            )
            self.expenses.to_csv(self.file_name, index=False)

    # ===========================
    # Generate Fake Data
    # ===========================
    def generate_fake_data(self):

        fake = Faker()

        categories = [
            "Food",
            "Travel",
            "Shopping",
            "Medical",
            "Bills",
            "Fuel",
            "Entertainment",
            "Education",
            "Grocery",
            "Sports"
        ]

        fake_data = []

        for i in range(50):

            fake_data.append({
                "Category": random.choice(categories),
                "Amount": round(random.uniform(100, 10000), 2),
                "Date": fake.date_between(
                    start_date="-2y",
                    end_date="today"
                )
            })

        fake_df = pd.DataFrame(fake_data)

        self.expenses = pd.concat(
            [self.expenses, fake_df],
            ignore_index=True
        )

        self.expenses.to_csv(self.file_name, index=False)

        print("\n50 Fake Expenses Generated Successfully!")
       # ===========================
    # Add Expense
    # ===========================
    def add_expense(self):

        category = input("Enter Expense Category: ").strip().title()

        while True:
            try:
                amount = float(input("Enter Expense Amount: "))

                if amount <= 0:
                    print("Amount must be greater than 0.")
                else:
                    break

            except ValueError:
                print("Please enter a valid amount.")

        date = input("Enter Date (YYYY-MM-DD): ")

        new_expense = pd.DataFrame({
            "Category": [category],
            "Amount": [amount],
            "Date": [date]
        })

        self.expenses = pd.concat(
            [self.expenses, new_expense],
            ignore_index=True
        )

        self.expenses.to_csv(self.file_name, index=False)

        print("\nExpense Added Successfully.")

    # ===========================
    # View All Expenses
    # ===========================
    def view_expenses(self):

        self.expenses = pd.read_csv(self.file_name)

        if self.expenses.empty:
            print("\nNo expenses found.")
        else:
            print("\n========== ALL EXPENSES ==========\n")
            print(self.expenses.to_string(index=False))
     # ===========================
    # Search Expense by Category
    # ===========================
    def search_category(self):

        self.expenses = pd.read_csv(self.file_name)

        if self.expenses.empty:
            print("\nNo expenses available.")
            return

        category = input("Enter Category to Search: ").strip().title()

        # Remove extra spaces and standardize category names
        self.expenses["Category"] = (
            self.expenses["Category"]
            .astype(str)
            .str.strip()
            .str.title()
        )

        result = self.expenses[
            self.expenses["Category"] == category
        ]

        if result.empty:
            print(f"\nNo expense found for '{category}'.")
        else:
            print(f"\nExpenses in '{category}' Category:\n")
            print(result.to_string(index=False))

            total = result["Amount"].sum()
            average = result["Amount"].mean()

            print(f"\nCategory Total   = Rs. {total:.2f}")
            print(f"Category Average = Rs. {average:.2f}")

    # ===========================
    # Calculate Total Expense
    # ===========================
    def total_expense(self):

        self.expenses = pd.read_csv(self.file_name)

        if self.expenses.empty:
            print("\nNo expenses available.")
        else:
            total = self.expenses["Amount"].sum()
            print(f"\nTotal Expense = Rs. {total:.2f}")

    # ===========================
    # Calculate Average Expense
    # ===========================
    def average_expense(self):

        self.expenses = pd.read_csv(self.file_name)

        if self.expenses.empty:
            print("\nNo expenses available.")
        else:
            average = self.expenses["Amount"].mean()
            print(f"\nAverage Expense = Rs. {average:.2f}")
     # ===========================
    # Save Data
    # ===========================
    def save_data(self):

        self.expenses.to_csv(self.file_name, index=False)
        print("\nData Saved Successfully!")

 


 # =====================================
# Main Program
# =====================================

tracker = ExpenseTracker()

while True:

    print("\n========== EXPENSE TRACKER ==========")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expense by Category")
    print("4. Calculate Total Expense")
    print("5. Calculate Average Expense")
    print("6. Save Data")
    print("7. Generate 50 Fake Expenses")
    print("8. Exit")
   

    choice = input("\nEnter your choice: ")

    if choice == "1":
        tracker.add_expense()

    elif choice == "2":
        tracker.view_expenses()

    elif choice == "3":
        tracker.search_category()

    elif choice == "4":
        tracker.total_expense()

    elif choice == "5":
        tracker.average_expense()

    elif choice == "6":
        tracker.save_data()

    elif choice == "7":
        tracker.generate_fake_data()


    elif choice == "8":
        print("\nThank you for using Expense Tracker!")
        break

    else:
        print("\nInvalid Choice! Please Try Again.")