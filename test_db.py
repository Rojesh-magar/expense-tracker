from db import connect, add_expense, get_expenses, total_between, delete_expense

def test_add_expense1():
    conn = connect(":memory:")
    assert add_expense(conn, 25, "2020-12-21", "Book", "library") == True
    assert len(get_expenses(conn)) == 1

def test_add_expense2():
    conn = connect(":memory:")
    assert add_expense(conn, -25, "2020-12-11", "Book", "library") == False
    assert len(get_expenses(conn)) == 0

def test_total_between():
    conn = connect(":memory:")
    add_expense(conn, 25, "2020-12-11", "Book", "library")
    add_expense(conn, 25, "2020-12-19", "Book2", "library")
    add_expense(conn, 25, "2020-11-20", "Book3", "library")
    assert total_between(conn, "2020-12-01", "2020-12-31") == 50
    assert total_between(conn, "2025-12-01", "2025-12-31") == 0

def test_delete_expense():
    conn = connect(":memory:")
    add_expense(conn, 25, "2020-12-11", "Book", "library")
    assert delete_expense(conn, 1) == True
    assert get_expenses(conn) == []
    assert delete_expense(conn, 99) == False