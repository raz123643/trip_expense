
from ui import read_expense_amount, read_name, read_item

def handle_add_expense(expenses:dict):
    name = input("Who paid?")
    if not is_name_in_trip(name, expenses):
        print("Name not found")
        return
    item = read_item()
    price = read_expense_amount()
    if item in dict[name]:
        print("Expense already inserted")
    else:
        dict[name][item] = price
        print("Expense added")
    return

def is_name_in_trip(name:str , expenses:dict):
    for key in expenses:
        if key == name:
            return True
    return False

def remove_expense(expenses:dict, name:str, item:str) -> None:
    del expenses[name][item] 

def handle_remove_expense(expenses:dict):
    name = read_name()
    item = read_item()
    if name in expenses and item in expenses[name]:
        remove_expense(expenses, name, item)

def handle_add_friend(expenses:dict):
    name = read_name()
    if is_name_in_trip:
        print(f"{name} is in the trip already")
    else:
        expenses[name] = ""
<<<<<<< HEAD
    return

      
=======
    return
>>>>>>> b1d8f63b46a6dd04345c00c7995fd0c3e01c0c67
