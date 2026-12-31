from db import connect, add_expense, get_expenses, total_between, delete_expense
conn = connect()

while True:
    print("=== Expense Tracker ===")
    print("1. Add expense")
    print("2. Show expenses")
    print("3. Total for a date range")
    print("4. Delete expense")
    print("5. Quit")
    try:
        n = int(input("Choose: "))
        if n == 1:
            amount = float(input("Enter amount as number: "))
            date = input("Enter date (Year-month-day): ")
            purpose = input("Add remark: ")
            place = input("Add place: ")
            if (add_expense(conn, amount, date, purpose, place)):
                print("Expense added succesfully")
            else:
                print("Please enter a valid expense amount")
        elif n == 2:
            row = get_expenses(conn)
            if not row:
                print("Database empty :)")
            else:
                for item in row:
                    a, b, c, d, e = item
                    print(f"{a}. {c} ${b:.2f} {d} @ {e}")
        elif n == 5:
            break
        else:
            print("Building still in progress...")
    except ValueError:
        print("Please give a valid input.")