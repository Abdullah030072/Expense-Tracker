import pandas as pd
import random
from faker import Faker

from file_handler import FileHandler
from date_validator import DateValidator


class ExpenseTracker:

    # =====================================
    # Constructor
    # =====================================
    def __init__(self):

        # File Handler Object
        self.file = FileHandler()

        # Create CSV file if it doesn't exist
        self.file.create_file()

        # Read Existing Data
        self.expenses = self.file.read_data()

    # =====================================
    # Reload Latest Data
    # =====================================
    def load_data(self):

        self.expenses = self.file.read_data()

    # =====================================
    # Save Current Data
    # =====================================
    def save_data(self):

        self.file.save_data(self.expenses)

        print("\nData Saved Successfully!")

    # =====================================
    # Add Expense
    # =====================================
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

                print("Invalid Amount! Please enter a number.")

        # Date Validation
        while True:

            date = input("Enter Date (YYYY-MM-DD): ").strip()

            if DateValidator.validate_date(date):
                break

            print("Invalid Date! Please enter date in YYYY-MM-DD format.")

        # Create DataFrame of New Expense
        new_expense = pd.DataFrame({

            "Category": [category],
            "Amount": [amount],
            "Date": [date]

        })

        # Add New Expense
        self.expenses = pd.concat(
            [self.expenses, new_expense],
            ignore_index=True
        )

        # Save into CSV
        self.save_data()

        print("\nExpense Added Successfully!")
    # =====================================
    # View All Expenses
    # =====================================
    def view_expenses(self):

        self.load_data()

        if self.expenses.empty:

            print("\nNo Expenses Found.")
            return

        print("\n========== ALL EXPENSES ==========\n")
        print(self.expenses.to_string(index=False))

    # =====================================
    # Search Expense By Category
    # =====================================
    def search_category(self):

        self.load_data()

        if self.expenses.empty:

            print("\nNo Expenses Available.")
            return

        category = input(
            "Enter Category to Search: "
        ).strip().title()

        # Remove Extra Spaces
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

            print(
                f"\nNo Expense Found For '{category}'."
            )

        else:

            print(
                f"\n========== {category.upper()} EXPENSES ==========\n"
            )

            print(result.to_string(index=False))

            total = result["Amount"].sum()

            average = result["Amount"].mean()

            print(f"\nCategory Total   : Rs. {total:.2f}")

            print(f"Category Average : Rs. {average:.2f}")
    # =====================================
    # Calculate Total Expense
    # =====================================
    def total_expense(self):

        self.load_data()

        if self.expenses.empty:
            print("\nNo Expenses Available.")
            return

        total = self.expenses["Amount"].sum()

        print(f"\nTotal Expense = Rs. {total:.2f}")

    # =====================================
    # Calculate Average Expense
    # =====================================
    def average_expense(self):

        self.load_data()

        if self.expenses.empty:
            print("\nNo Expenses Available.")
            return

        average = self.expenses["Amount"].mean()

        print(f"\nAverage Expense = Rs. {average:.2f}")

    # =====================================
    # Monthly Expense Report
    # =====================================
    def monthly_expense(self):

        self.load_data()

        if self.expenses.empty:
            print("\nNo Expenses Available.")
            return

        month = input("Enter Month (1-12): ").strip()

        year = input("Enter Year (YYYY): ").strip()

        try:

            month = int(month)
            year = int(year)

            self.expenses["Date"] = pd.to_datetime(
                self.expenses["Date"]
            )

            result = self.expenses[
                (self.expenses["Date"].dt.month == month)
                &
                (self.expenses["Date"].dt.year == year)
            ]

            if result.empty:

                print("\nNo Expenses Found For This Month.")

            else:

                print("\n========== MONTHLY REPORT ==========\n")

                print(result.to_string(index=False))

                total = result["Amount"].sum()

                average = result["Amount"].mean()

                print(f"\nMonthly Total   = Rs. {total:.2f}")

                print(f"Monthly Average = Rs. {average:.2f}")

        except ValueError:

            print("\nInvalid Month or Year.")

    # =====================================
    # Generate 50 Fake Expenses
    # =====================================
    def generate_fake_data(self):

        self.load_data()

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

        fake_expenses = []

        for _ in range(50):

            fake_expenses.append({

                "Category": random.choice(categories),

                "Amount": round(
                    random.uniform(100, 10000),
                    2
                ),

                "Date": fake.date_between(
                    start_date="-2y",
                    end_date="today"
                ).strftime("%Y-%m-%d")

            })

        fake_df = pd.DataFrame(fake_expenses)

        self.expenses = pd.concat(
            [self.expenses, fake_df],
            ignore_index=True
        )

        self.save_data()

        print("\n50 Fake Expenses Added Successfully!")

    # =====================================
    # Delete Expense By Category
    # =====================================
    def delete_category(self):

        self.load_data()

        if self.expenses.empty:

            print("\nNo Expenses Available.")
            return

        category = input(
            "Enter Category To Delete: "
        ).strip().title()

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

            print("\nCategory Not Found.")

        else:

            self.expenses = self.expenses[
                self.expenses["Category"] != category
            ]

            self.save_data()

            print(
                f"\nAll '{category}' Expenses Deleted Successfully!"
            )

    # =====================================
    # Expense Summary
    # =====================================
    def summary(self):

        self.load_data()

        if self.expenses.empty:

            print("\nNo Expenses Available.")
            return

        print("\n========== EXPENSE SUMMARY ==========\n")

        print(
            self.expenses.groupby("Category")["Amount"]
            .sum()
            .reset_index()
            .to_string(index=False)
        )
