import json
from datetime import datetime


def load_data():
    try:
        with open("data.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"income": 0, "expense": 0, "transactions": []}


def save_data(data):
    with open("data.json", "w") as file:
        json.dump(data, file)


def add_income(data):
    amount = float(input("Enter income amount: "))
    data["income"] += amount

    transaction = {
        "type": "income",
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    data["transactions"].append(transaction)
    save_data(data)
    print("✅ Income added!")


def add_expense(data):
    amount = float(input("Enter expense amount: "))
    data["expense"] += amount

    transaction = {
        "type": "expense",
        "amount": amount,
        "date": datetime.now().strftime("%Y-%m-%d")
    }

    data["transactions"].append(transaction)
    save_data(data)
    print("Expense added!")


def view_transactions(data):
    if not data["transactions"]:
        print("No transactions found.")
        return

    print("\n--- Transactions ---")
    for t in data["transactions"]:
        print(f"{t['date']} | {t['type'].capitalize()} | ₹{t['amount']}")


def show_balance(data):
    balance = data["income"] - data["expense"]
    print(f"\nTotal Income: ₹{data['income']}")
    print(f"Total Expense: ₹{data['expense']}")
    print(f"Balance: ₹{balance}")


def menu():
    print("\n1. Add Income")
    print("2. Add Expense")
    print("3. View Transactions")
    print("4. Show Balance")
    print("5. Exit")


def main():
    data = load_data()

    while True:
        menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            add_income(data)
        elif choice == "2":
            add_expense(data)
        elif choice == "3":
            view_transactions(data)
        elif choice == "4":
            show_balance(data)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
