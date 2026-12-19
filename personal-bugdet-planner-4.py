income = 0
expenses = []
budget = 0

while True:

    print("\n===== PERSONAL BUDGET PLANNER =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View Budget Summary")
    print("4. View Expense History")
    print("5. Set Monthly Budget")
    print("6. Delete Expense")
    print("7. Search by Category")
    print("8. Show Highest Expense")
    print("9. Category-wise Spending")
    print("10. Update Expense")
    print("11.Lowest Expense")
    print("12.Avrage Expense")
    print("13.Count total Expnse")
    print("14. Exit")

    choice = input("\nEnter your choice: ")

    
    if choice == "1":

        try:
            amount = float(input("Enter income amount: "))

            if amount <= 0:
                print("Enter a positive amount.")
            else:
                income += amount
                print("Income added successfully!")

        except ValueError:
            print("Enter a valid amount.")

    
    elif choice == "2":

        category = input("Enter expense category: ").strip()

        if not category:
            print("Category cannot be empty.")
            continue

        try:
            amount = float(input("Enter expense amount: "))

            if amount <= 0:
                print("Enter a positive amount.")
            else:
                expenses.append([category, amount])
                print("Expense added successfully!")

                total = 0
                for expense in expenses:
                    total += expense[1]

                if budget > 0 and total > budget:
                    print("Warning! Monthly budget exceeded.")

        except ValueError:
            print("Enter a valid amount.")

    
    elif choice == "3":

        total_expense = 0

        for expense in expenses:
            total_expense += expense[1]

        balance = income - total_expense

        print("\n===== BUDGET SUMMARY =====")
        print("Total Income: Rs.", income)
        print("Total Expenses: Rs.", total_expense)
        print("Remaining Balance: Rs.", balance)

        if budget > 0:
            remaining = budget - total_expense
            print("Monthly Budget: Rs.", budget)
            print("Budget Remaining: Rs.", remaining)

            if remaining < 0:
                print("Budget Exceeded!")
            else:
                print("You are within your budget.")
        else:
            print("Monthly budget is not set.")

    
    elif choice == "4":

        if not expenses:
            print("No expenses found.")
        else:
            print("\n===== EXPENSE HISTORY =====")

            for i, expense in enumerate(expenses, 1):
                print(i, expense[0], "- Rs.", expense[1])

    
    elif choice == "5":

        try:
            amount = float(input("Enter monthly budget: "))

            if amount <= 0:
                print("Budget must be positive.")
            else:
                budget = amount
                print("Monthly budget set successfully!")

        except ValueError:
            print("Enter a valid amount.")

    
    elif choice == "6":

        if not expenses:
            print("No expenses to delete.")
        else:
            for i, expense in enumerate(expenses, 1):
                print(i, expense[0], "- Rs.", expense[1])

            try:
                number = int(input("Enter expense number to delete: "))

                if 1 <= number <= len(expenses):
                    expenses.pop(number - 1)
                    print("Expense deleted successfully!")
                else:
                    print("Invalid expense number.")

            except ValueError:
                print("Enter a valid number.")

    
    elif choice == "7":

        category = input("Enter category to search: ").strip()
        found = False

        for expense in expenses:
            if expense[0].lower() == category.lower():
                print(expense[0], "- Rs.", expense[1])
                found = True

        if not found:
            print("Category not found.")

    
    elif choice == "8":

        if not expenses:
            print("No expenses found.")
        else:
            highest = expenses[0]

            for expense in expenses:
                if expense[1] > highest[1]:
                    highest = expense

            print("\n===== HIGHEST EXPENSE =====")
            print("Category:", highest[0])
            print("Amount: Rs.", highest[1])

    
    elif choice == "9":

        if not expenses:
            print("No expenses found.")
        else:
            categories = {}

            for expense in expenses:
                category = expense[0].lower()

                if category in categories:
                    categories[category] += expense[1]
                else:
                    categories[category] = expense[1]

            print("\n===== CATEGORY-WISE SPENDING =====")

            for category, amount in categories.items():
                print(category, "- Rs.", amount)

    
    elif choice == "10":

        if not expenses:
            print("No expenses to update.")
        else:
            for i, expense in enumerate(expenses, 1):
                print(i, expense[0], "- Rs.", expense[1])

            try:
                number = int(input("Enter expense number to update: "))

                if 1 <= number <= len(expenses):

                    category = input("Enter new category: ").strip()

                    if not category:
                        print("Category cannot be empty.")
                        continue

                    amount = float(input("Enter new amount: "))

                    if amount <= 0:
                        print("Amount must be positive.")
                    else:
                        expenses[number - 1][0] = category
                        expenses[number - 1][1] = amount
                        print("Expense updated successfully!")

                else:
                    print("Invalid expense number.")

            except ValueError:
                print("Enter valid details.")

    elif choice == "11":

        if not expenses:
            print("No expenses found.")
        else:
            lowest = expenses[0]

            for expense in expenses:
                if expense[1] < lowest[1]:
                    lowest = expense

            print("\n===== LOWEST EXPENSE =====")
            print("Category:", lowest[0])
            print("Amount: Rs.", lowest[1])
    elif choice == "12":

        if not expenses:
            print("No expenses found.")
        else:
            total = 0

            for expense in expenses:
                total += expense[1]

            average = total / len(expenses)

            print("Average Expense: Rs.", round(average, 2))

    elif choice=="13":
        print("Total expense records:",len(expenses))

    elif choice == "14":

        print("Thank you for using Personal Budget Planner!")
        break

    else:
        print("Invalid choice! Please try again.")