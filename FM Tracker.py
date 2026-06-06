# Financial Management App

income = 0
expenses = 0


# Function to add income
def add_income():
    global income

    try:
        amount = float(input("Enter income amount: ₦"))

        if amount <= 0:
            print("Income must be greater than 0")
        else:
            income += amount
            print(f"₦{amount} added successfully!")

    except ValueError:
        print("Invalid input. Please enter a number.")


# Function to add expense
def add_expense():
    global expenses

    try:
        amount = float(input("Enter expense amount: ₦"))

        if amount <= 0:
            print("Expense must be greater than 0")
        else:
            expenses += amount
            print(f"₦{amount} recorded successfully!")

    except ValueError:
        print("Invalid input. Please enter a number.")


# Function to calculate balance
def get_balance():
    return income - expenses


# Function to display summary
def financial_summary():

    balance = get_balance()

    print("\n===== FINANCIAL SUMMARY =====")
    print(f"Total Income : ₦{income}")
    print(f"Total Expense: ₦{expenses}")
    print(f"Balance      : ₦{balance}")

    if balance > 0:
        print("Status: Profit/Savings")
    elif balance < 0:
        print("Status: Deficit")
    else:
        print("Status: Break Even")


# Main Menu Function
def menu():

    while True:

        print("\n===== FINANCIAL MANAGEMENT APP =====")
        print("1. Add Income")
        print("2. Add Expense")
        print("3. View Balance")
        print("4. Financial Summary")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_income()

        elif choice == "2":
            add_expense()

        elif choice == "3":
            print(f"\nCurrent Balance: ₦{get_balance()}")

        elif choice == "4":
            financial_summary()

        elif choice == "5":
            print("Thank you for using the app.")
            break

        else:
            print("Invalid option. Please try again.")


# Run Application
menu()