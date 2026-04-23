import os

FILE_NAME = "expenses.txt"

# Function to add expense
def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (Food, Travel, etc.): ")
    amount = input("Enter amount: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{date},{category},{amount}\n")

    print("✅ Expense added successfully!\n")


# Function to view all expenses
def view_expenses():
    if not os.path.exists(FILE_NAME):
        print("⚠️ No expenses found.\n")
        return

    print("\n--- All Expenses ---")
    with open(FILE_NAME, "r") as file:
        for line in file:
            date, category, amount = line.strip().split(",")
            print(f"Date: {date} | Category: {category} | Amount: ₹{amount}")
    print()


# Function to show total expenses
def total_expense():
    if not os.path.exists(FILE_NAME):
        print("⚠️ No expenses found.\n")
        return

    total = 0
    with open(FILE_NAME, "r") as file:
        for line in file:
            _, _, amount = line.strip().split(",")
            total += float(amount)

    print(f"\n💰 Total Expense: ₹{total}\n")


# Main menu
def menu():
    while True:
        print("====== Expense Tracker ======")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Show Total Expense")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expense()
        elif choice == "4":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice. Try again.\n")


# Run program
menu()
