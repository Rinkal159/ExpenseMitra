from flask import Flask, render_template, request, redirect, flash, send_file
from cs50 import SQL
from helpers import format, message_and_redirect
from datetime import datetime
import csv

app = Flask(__name__)
app.secret_key = "SECRET2026"

# adding custom filter
app.jinja_env.filters["format"] = format

db = SQL("sqlite:///expenses.db")

CATEGORIES = ["Food", "Transport", "Rent", "Utilities", "Other"]



# dashboard
@app.route("/", methods=["GET", "POST"])
def index():
    filtered = False
    filter_total = 0
    
    if request.method == "GET":
        expenses = db.execute("SELECT * FROM expenses ORDER BY date DESC")
        pie_data = db.execute("SELECT category, SUM(amount) as total FROM expenses GROUP BY category")
        bar_data = db.execute("SELECT date, SUM(amount) as total FROM expenses GROUP BY date ORDER BY date DESC LIMIT 5")
        

    else:
        filtered = True
        start_date = request.form.get("start")
        end_date = request.form.get("end")
        category = request.form.get("category")

        if not start_date:
            return message_and_redirect("Must provide Starting date to filter expenses", "error")
        if not end_date:
            return message_and_redirect("Must provide Ending date to filter expenses", "error")
        if not category:
            return message_and_redirect("Must provide Category to filter expenses", "error")

        try:
            datetime.strptime(start_date, "%Y-%m-%d")
            datetime.strptime(end_date, "%Y-%m-%d")
        except ValueError:
            return message_and_redirect("Invalid Date", "error")
        
        if end_date < start_date:
            return message_and_redirect("End date cannot be before the start date", "error")
            

        if category == "all":
            expenses = db.execute(
                "SELECT * FROM expenses WHERE date BETWEEN ? AND ? ORDER BY date DESC",
                start_date,
                end_date,
            )
            pie_data = db.execute("SELECT category, SUM(amount) as total FROM expenses WHERE date BETWEEN ? AND ? GROUP BY category", start_date, end_date)
            bar_data = db.execute("SELECT date, SUM(amount) as total FROM expenses WHERE date BETWEEN ? AND ? GROUP BY date ORDER BY date DESC LIMIT 5", start_date, end_date)
            
        else:
            expenses = db.execute(
                "SELECT * FROM expenses WHERE category = ? AND date BETWEEN ? AND ? ORDER BY date DESC",
                category,
                start_date,
                end_date,
            )
            pie_data = db.execute("SELECT category, SUM(amount) as total FROM expenses WHERE category = ? AND date BETWEEN ? AND ? GROUP BY category", category, start_date, end_date)
            bar_data = db.execute("SELECT date, SUM(amount) as total FROM expenses WHERE category = ? AND date BETWEEN ? AND ? GROUP BY date ORDER BY date DESC LIMIT 5", category, start_date, end_date)

    total = 0
    for expense in expenses:
        total += expense["amount"]
        
    if filtered:
        filter_total = total
        
        
    pie_chart_categories = []
    pie_chart_amounts = []
    bar_chart_dates = []
    bar_chart_amounts = []
    
    for val in pie_data:
        if val["category"]:
            pie_chart_categories.append(val["category"])
        if val["total"]:
            pie_chart_amounts.append(val["total"])
            
    for val in bar_data:
        if val["date"]:
            bar_chart_dates.append(val["date"])
        if val["total"]:
            bar_chart_amounts.append(val["total"])
        

    return render_template(
        "index.html", 
        categories=CATEGORIES, 
        expenses=expenses, 
        total=round(total, 2), 
        filter_total=round(filter_total, 2),
        pie_chart_categories=pie_chart_categories, 
        pie_chart_amounts=pie_chart_amounts,
        bar_chart_dates=bar_chart_dates,
        bar_chart_amounts=bar_chart_amounts
    )


# add an expense
@app.route("/add", methods=["POST"])
def add_expense():
    description = request.form.get("description")
    amount = request.form.get("amount")
    date = request.form.get("date")
    category = request.form.get("category")

    if not description:
        return message_and_redirect("Must provide description to add an expense", "error")
    if not amount:
        return message_and_redirect("Must provide Amount to add an expense", "error")
    if float(amount) <= 0:
        return message_and_redirect("Amount must be positive", "error")
    if not date:
        return message_and_redirect("Must provide Date to add an expense", "error")
    if not category:
        return message_and_redirect("Must provide Category to add an expense", "error")
    if category not in CATEGORIES:
        return message_and_redirect("Invalid Category", "error")

    try:
        datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        return message_and_redirect("Invalid Date", "error")

    db.execute(
        "INSERT INTO expenses (description, amount, date, category) VALUES (?, ?, ?, ?)",
        description,
        amount,
        date,
        category,
    )

    return message_and_redirect("Successfully added an expense", "success")


# delete an expense
@app.route("/delete", methods=["POST"])
def delete():
    id = request.form.get("id")
    if id:
        db.execute("DELETE FROM expenses WHERE id = ?", id)

    return message_and_redirect("Successfully deleted an expense", "success")



@app.route("/download")
def download():
    data = db.execute("SELECT description, amount, category, date FROM expenses ORDER BY date ASC")
    
    with open("static/expenses.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["description", "amount", "category", "date"])
        writer.writeheader()
        writer.writerows(data)
        
    return send_file(
        "static/expenses.csv",
        as_attachment=True
    )
    

if __name__ == "__main__":
    app.run(debug=True)
