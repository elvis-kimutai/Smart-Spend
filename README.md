# SmartSpend – Expense Tracker System
**Student:** Evans Cheruiyot | **Reg:** IS/2056/23

A simple, efficient personal expense tracking web application built with Flask (Python) and vanilla JavaScript.

---

## Features
- ✅ Record daily expenses with description, amount, category, date, and notes
- ✅ 7 expense categories: Food, Transport, Bills, Entertainment, Health, Shopping, Other
- ✅ Dashboard with summary stats and spending breakdown
- ✅ Set monthly budget limits per category with visual progress bars
- ✅ Budget overspend alerts and notifications
- ✅ Spending reports with bar, donut, and line charts
- ✅ Filter expenses by category and month
- ✅ Edit and delete expenses
- ✅ KES (Kenyan Shilling) currency support

---

## Project Structure
```
smartspend/
├── app.py               # Flask backend (API + routing)
├── requirements.txt     # Python dependencies
├── README.md
└── templates/
    └── index.html       # Frontend (HTML + CSS + JS + Chart.js)
```

---

## Setup & Running

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
python app.py
```

### 3. Open in browser
```
http://localhost:5000
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/expenses` | Get all expenses (filter: `?month=YYYY-MM&category=food`) |
| POST | `/api/expenses` | Add a new expense |
| PUT | `/api/expenses/<id>` | Update an expense |
| DELETE | `/api/expenses/<id>` | Delete an expense |
| GET | `/api/summary` | Get monthly summary + charts data |
| GET | `/api/budgets` | Get all budget limits |
| PUT | `/api/budgets` | Update budget limits |

---

## Technology Stack
- **Frontend:** HTML5, CSS3, JavaScript (ES6+), Chart.js
- **Backend:** Python 3, Flask
- **Database:** In-memory (prototype) → can be migrated to MySQL

---

## Next Steps (Production)
- Migrate data store to MySQL database using SQLAlchemy
- Add user authentication (login/register)
- Add CSV/PDF export
- Deploy to a cloud server (e.g., PythonAnywhere, Railway)
