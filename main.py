from expense_tracker import ExpenseTracker


def main():

    tracker = ExpenseTracker()

    while True:

        print("==========================================")
        print("         EXPENSE TRACKER SYSTEM")
        print("==========================================")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Search Expense By Category")
        print("4. Calculate Total Expense")
        print("5. Calculate Average Expense")
        print("6. Monthly Expense Report")
        print("7. Generate 50 Fake Expenses")
        print("8. Delete Expense By Category")
        print("9. Expense Summary")
        print("10. Exit")

        choice = input("\nEnter Your Choice: ").strip()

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

            tracker.monthly_expense()


        elif choice == "7":

            tracker.generate_fake_data()

        elif choice == "8":

            tracker.delete_category()

        elif choice == "9":

            tracker.summary()


        elif choice == "10":

            print("\nThank You For Using Expense Tracker.")
            break

        else:

            print("\nInvalid Choice! Please Try Again.")


if __name__ == "__main__":
    main()