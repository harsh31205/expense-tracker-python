from flask import Flask, render_template, request, redirect, url_for
import json
import os
from datetime import datetime

app = Flask(__name__)

FILE = "data.json"


# Load data from JSON file
def load_data():
    if not os.path.exists(FILE):
        return {
            "income": 0,
            "expense": 0,
            "transactions": []
        }

    with open(FILE, "r") as f:
        return json.load(f)


# Save data to JSON file
def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)


# Home page
@app.route("/")
def home():
    data = load_data()

    balance = data["income"] - data["expense"]

    return render_template(
        "index.html",
        income=data["income"],
        expense=data["expense"],
        balance=balance,
        transactions=data["transactions"]
    )


# Add Income
@app.route("/add_income", methods=["POST"])
def add_income():
    data = load_data()

    amount = float(request.form["amount"])
    category = request.form["category"]

    data["income"] += amount

    data["transactions"].append({
        "type": "Income",
        "amount": amount,
        "category": category,
        "date": datetime.now().strftime("%d-%m-%Y %H:%M")
    })

    save_data(data)

    return redirect(url_for("home"))

# Add Expense
@app.route("/add_expense", methods=["POST"])
def add_expense():
    data = load_data()

    amount = float(request.form["amount"])
    category = request.form["category"]

    data["expense"] += amount

    data["transactions"].append({
        "type": "Expense",
        "amount": amount,
        "category": category,
        "date": datetime.now().strftime("%d-%m-%Y %H:%M")
    })

    save_data(data)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)