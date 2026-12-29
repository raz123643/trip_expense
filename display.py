def menu():
    print("===Trip expenses===")
    print("1. Current balance")
    print("2. New expense")
    #Bonus: print("3. Payments history")
    return

expenses ={"david": {"bus":15, "car": 145, "hotel":550},
     "avi": {"ski": 200, "flight":700}
 
 }

def show_expenses(expenses:dict) -> None:
    expense_sum = 0
    expense_number = 0
    for name in expenses:
        print(f"{name} expenses:")
        expense_number = 1

        for expense in expenses[name]:
            print(f"{expense_number}. {expense}: {expenses[name][expense]}")
            expense_sum += expenses[name][expense] 
            expense_number += 1

        print()
    print(f"Total expenses: {expense_sum}")


show_expenses(expenses)