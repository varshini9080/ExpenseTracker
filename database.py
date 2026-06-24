import sqlite3

conn = sqlite3.connect("expense_tracker.db")

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    category TEXT,
    amount REAL,
    note TEXT
)
""")

conn.commit()

conn.close()

print("Expenses table created successfully!")