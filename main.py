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
                print("Expense added successfully")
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
        elif n == 3:
            start = input("Enter start date: ")
            end = input("Enter end date: ")
            total = total_between(conn, start, end)
            print(f"The total between {start} to {end} is ${total:.2f}.")
        elif n == 4:
            del_id = int(input("Please enter the id: "))
            if(delete_expense(conn, del_id)):
                print("Expense deleted successfully")
            else:
                print("Expense delete failed")
        elif n == 5:
            break
        else:
            print("Please choose a number from 1 to 5.")
    except ValueError:
        print("Please give a valid input.")