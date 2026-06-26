from flask import Flask, render_template, request, jsonify
from datetime import datetime, date
import json
import os

app = Flask(__name__)

# In-memory database (acts as our data store for the prototype)
expenses = [
    {"id": 1, "description": "Supermarket groceries", "amount": 850.00, "category": "food", "date": "2026-03-10", "note": "Weekly shop"},
    {"id": 2, "description": "Matatu fare to CBD", "amount": 50.00, "category": "transport", "date": "2026-03-11", "note": ""},
    {"id": 3, "description": "KPLC Token", "amount": 500.00, "category": "bills", "date": "2026-03-09", "note": "Monthly top-up"},
    {"id": 4, "description": "Java House lunch", "amount": 650.00, "category": "food", "date": "2026-03-11", "note": ""},
    {"id": 5, "description": "Netflix subscription", "amount": 1200.00, "category": "entertainment", "date": "2026-03-08", "note": "Monthly"},
    {"id": 6, "description": "Pharmacy - paracetamol", "amount": 120.00, "category": "health", "date": "2026-03-07", "note": ""},
    {"id": 7, "description": "Naivas weekly shop", "amount": 1200.00, "category": "food", "date": "2026-03-05", "note": ""},
    {"id": 8, "description": "Uber to airport", "amount": 800.00, "category": "transport", "date": "2026-03-04", "note": ""},
]

budgets = {
    "food": 5000,
    "transport": 3000,
    "bills": 4000,
    "entertainment": 2000,
    "health": 1500,
    "shopping": 3000,
    "other": 1000,
}

next_id = 9

CATEGORIES = ["food", "transport", "bills", "entertainment", "health", "shopping", "other"]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/expenses", methods=["GET"])
def get_expenses():
    month = request.args.get("month")
    category = request.args.get("category")
    filtered = expenses[:]
    if month:
        filtered = [e for e in filtered if e["date"].startswith(month)]
    if category and category != "all":
        filtered = [e for e in filtered if e["category"] == category]
    filtered.sort(key=lambda x: x["date"], reverse=True)
    return jsonify(filtered)

@app.route("/api/expenses", methods=["POST"])
def add_expense():
    global next_id
    data = request.json
    expense = {
        "id": next_id,
        "description": data["description"],
        "amount": float(data["amount"]),
        "category": data["category"],
        "date": data["date"],
        "note": data.get("note", ""),
    }
    expenses.append(expense)
    next_id += 1
    return jsonify(expense), 201

@app.route("/api/expenses/<int:expense_id>", methods=["PUT"])
def update_expense(expense_id):
    data = request.json
    for e in expenses:
        if e["id"] == expense_id:
            e["description"] = data.get("description", e["description"])
            e["amount"] = float(data.get("amount", e["amount"]))
            e["category"] = data.get("category", e["category"])
            e["date"] = data.get("date", e["date"])
            e["note"] = data.get("note", e["note"])
            return jsonify(e)
    return jsonify({"error": "Not found"}), 404

@app.route("/api/expenses/<int:expense_id>", methods=["DELETE"])
def delete_expense(expense_id):
    global expenses
    expenses = [e for e in expenses if e["id"] != expense_id]
    return jsonify({"success": True})

@app.route("/api/summary", methods=["GET"])
def get_summary():
    month = request.args.get("month", datetime.now().strftime("%Y-%m"))
    monthly = [e for e in expenses if e["date"].startswith(month)]
    total = sum(e["amount"] for e in monthly)
    by_category = {}
    for cat in CATEGORIES:
        cat_expenses = [e for e in monthly if e["category"] == cat]
        spent = sum(e["amount"] for e in cat_expenses)
        budget = budgets.get(cat, 0)
        by_category[cat] = {
            "spent": spent,
            "budget": budget,
            "percentage": round((spent / budget * 100) if budget > 0 else 0, 1),
        }
    # Monthly trend (last 6 months)
    trend = []
    current = datetime.now()
    for i in range(5, -1, -1):
        y = current.year
        m = current.month - i
        while m <= 0:
            m += 12
            y -= 1
        label = f"{y}-{m:02d}"
        month_total = sum(e["amount"] for e in expenses if e["date"].startswith(label))
        trend.append({"month": label, "total": month_total})
    return jsonify({
        "total": total,
        "count": len(monthly),
        "average": round(total / len(monthly), 2) if monthly else 0,
        "total_budget": sum(budgets.values()),
        "by_category": by_category,
        "trend": trend,
    })

@app.route("/api/budgets", methods=["GET"])
def get_budgets():
    return jsonify(budgets)

@app.route("/api/budgets", methods=["PUT"])
def update_budgets():
    data = request.json
    for cat, amount in data.items():
        if cat in budgets:
            budgets[cat] = float(amount)
    return jsonify(budgets)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
