import sqlite3

def connect(filename = "expenses.db"):
    conn = sqlite3.connect(filename)
    cur = conn.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS expenses (id INTEGER PRIMARY KEY, amount REAL, date TEXT, purpose TEXT, place TEXT)")
    return conn

def add_expense(conn, amount, date, purpose, place):
    if amount <= 0:
        return False
    else:
        conn.execute("INSERT INTO expenses (amount, date, purpose, place) VALUES (?, ?, ?, ?)", (amount, date, purpose, place))
        conn.commit()
        return True

def get_expenses(conn):
    return conn.execute("SELECT * FROM expenses ORDER BY date DESC").fetchall()

def total_between(conn, start, end):
    row = conn.execute("SELECT SUM(amount) FROM expenses WHERE date >= ? AND date <= ?", (start, end)).fetchone()
    if row[0] is None:
        return 0
    else:
        return row[0]


def delete_expense(conn, expense_id):
    cur = conn.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
    conn.commit
    return cur.rowcount > 0