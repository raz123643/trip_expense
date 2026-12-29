
from ui import read_expense_amount, read_name, read_item

def handle_add_expense(expenses:dict):
    name = read_name()
    if not is_name_in_trip(name, expenses):
        print("Name not found. ")
        return
    item = read_item()
    if item in expenses[name]:
        print("Expense already inserted (Remove and add an new expense for updating). ")
        return
    price = read_expense_amount()
    expenses[name] = {item : price}
    print("Expense added. ")
    return

def handle_remove_expense(expenses:dict):
    name = read_name()
    item = read_item()
    if name in expenses and item in expenses[name]:
        remove_expense(expenses, name, item)
        print(f"{name}'s expense on {item} removed. ")

def handle_add_friend(expenses:dict):
    name = read_name()
    if name in expenses:
        print(f"{name} is in the trip already. ")
    else:
        expenses[name] = ""
        print(f"{name} added. ")


def is_name_in_trip(name:str , expenses:dict):
    return name in expenses

def remove_expense(expenses:dict, name:str, item:str) -> None:
    del expenses[name][item] 
