from trip import sum_per_person, read_item, read_expense_amount, read_name, total_expenses


def menu():
    print()
    print("===Trip expenses===")
    print("1. Add friend")
    print("2. Add new expense")
    print("3. Remove expense")
    print("4. Show expenses history")
    print("5. Show total expenses")
    print("6. Show balance")
    print("7. Settle up")
    print("0. Exit")




def show_expenses(expenses:dict) -> None:
    expense_sum = 0
    expense_number = 0
    for name in expenses:
        print(f"{name} expenses: ")
        expense_number = 1

        for expense in expenses[name]:
            print(f"{expense_number}. {expense}: {expenses[name][expense]}")
            expense_sum += expenses[name][expense] 
            expense_number += 1

        print()
    print(f"Total expenses: {expense_sum}")
    
    

def show_total_expenses(expenses:dict) -> None:
   name = read_name()
   sum = sum_per_person(expenses, name)
   print(f"{name} spended {sum} ILS. ")



def show_balance(expenses:dict):
    participants = len(expenses)
    if participants == 0:
        print("There are no users in the system.")
        return
    
    expense_sum = total_expenses(expenses)
    avrg_expense = expense_sum/participants
    for name in expenses:
        sum_one_person = sum_per_person(expenses, name)
        dif = sum_one_person - avrg_expense
        if dif > 0:
            print(f"{name} gets {dif}. ")
        elif dif < 0:
            print(f"{name} owes {dif}. ")
        else:
            print(F"{name} is settled. ")

def show_settle_up(expenses:dict):
    print("Bonus, not written yet")



def show_settle_up(expenses:dict):
    print("Bonus. Not written yet. ")



