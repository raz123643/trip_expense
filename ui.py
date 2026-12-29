def read_name():
    name = "1"
    while name.isdigit():
        name = input("Name:")
    return name.capitalize().strip()

def read_expense_amount():
    expense = ""
    while not expense.isdigit():
        expense = input("Expense amount: ")
    return int(expense)

def read_item():
    item = ""
    while item == "":
        item = input("For what item? ")
    return item.lower().strip()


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
    
    

def show_total_expenses(expenses:dict) -> None:
   name = read_name()
   sum = sum_per_person(expenses, name)
   print(f"{name} payed {sum} ILS so far.")




def total_expenses(expenses:dict) -> int:
    expense_sum = 0
    for name in expenses:
        for expense in expenses[name]:
            expense_sum += expenses[name][expense] 
    return expense_sum


def show_balance(expenses:dict):
    if participants == 0:
            print("There are no users in the system.")
            return    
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
            print(f"{name} gets {dif}")
        elif dif < 0:
            print(f"{name} owes  {dif}")
        else:
            print(F"{name} is settled")

def show_settle_up(expenses:dict):
    print("Bonus, not written yet")



def sum_per_person(expenses:dict, name:str) ->int:
    sum = 0
    for item , expense in expenses[name]:
        sum += expense
    return sum

def show_settle_up(expenses:dict):
    print("Bonus. Not written yet. ")



def sum_per_person(expenses:dict, name:str) ->int:
    sum = 0
    for item , expense in expenses[name].items():
        sum += expense
    return sum

