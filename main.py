import sqlite3
import matplotlib.pyplot as plt

# ------------------ CRUD ------------------

def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category: ")
    amount = float(input("Enter amount: "))
    note = input("Enter note: ")

    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO expenses (date, category, amount, note) VALUES (?, ?, ?, ?)",
        (date, category, amount, note)
    )

    conn.commit()
    conn.close()

    print("Expense added successfully!")

def view_expenses():
    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM expenses")
    rows = cursor.fetchall()

    print("\n--- All Expenses ---")
    for row in rows:
        print(row)

    conn.close()

def update_expense():
    expense_id = int(input("Enter Expense ID to update: "))
    new_amount = float(input("Enter new amount: "))

    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE expenses SET amount = ? WHERE id = ?",
        (new_amount, expense_id)
    )

    conn.commit()
    conn.close()

    print("Expense updated successfully!")

def delete_expense():
    expense_id = int(input("Enter Expense ID to delete: "))

    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?",
        (expense_id,)
    )

    conn.commit()
    conn.close()

    print("Expense deleted successfully!")

# ------------------ ANALYTICS ------------------

def total_spending():
    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0] or 0

    conn.close()

    print("\nTotal Spending =", total)

def category_wise_spending():
    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
    """)

    rows = cursor.fetchall()

    print("\n--- Category Wise Spending ---")
    for category, total in rows:
        print(f"{category} = ₹{total}")

    conn.close()

def monthly_spending():
    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT substr(date, 1, 7), SUM(amount)
        FROM expenses
        GROUP BY substr(date, 1, 7)
    """)

    rows = cursor.fetchall()

    print("\n--- Monthly Spending ---")
    for month, total in rows:
        print(f"{month} = ₹{total}")

    conn.close()

# ------------------ CHARTS ------------------

def pie_chart():
    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT category, SUM(amount)
        FROM expenses
        GROUP BY category
    """)

    rows = cursor.fetchall()

    labels = [r[0] for r in rows]
    values = [r[1] for r in rows]

    plt.pie(values, labels=labels, autopct="%1.1f%%")
    plt.title("Expense Distribution")
    plt.show()

    conn.close()

def bar_chart():
    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT substr(date, 1, 7), SUM(amount)
        FROM expenses
        GROUP BY substr(date, 1, 7)
    """)

    rows = cursor.fetchall()

    months = [r[0] for r in rows]
    values = [r[1] for r in rows]

    plt.bar(months, values)
    plt.title("Monthly Spending")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.show()

    conn.close()

# ------------------ BUDGET ALERT ------------------

def budget_alert():
    budget = float(input("Enter your monthly budget: "))

    conn = sqlite3.connect("expense_tracker.db")
    cursor = conn.cursor()

    cursor.execute("SELECT SUM(amount) FROM expenses")
    total = cursor.fetchone()[0] or 0

    conn.close()

    print("\nBudget =", budget)
    print("Total Spent =", total)

    if total > budget:
        print("⚠️ Warning! You exceeded your budget!")
    else:
        print("✅ You are within your budget")

# ------------------ MAIN MENU ------------------

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Update Expense")
    print("4. Delete Expense")
    print("5. Total Spending")
    print("6. Category Wise Spending")
    print("7. Monthly Spending")
    print("8. Pie Chart")
    print("9. Bar Chart")
    print("10. Budget Check")
    print("11. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        update_expense()

    elif choice == "4":
        delete_expense()

    elif choice == "5":
        total_spending()

    elif choice == "6":
        category_wise_spending()

    elif choice == "7":
        monthly_spending()

    elif choice == "8":
        pie_chart()

    elif choice == "9":
        bar_chart()

    elif choice == "10":
        budget_alert()

    elif choice == "11":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")