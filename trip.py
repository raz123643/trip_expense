from ui import read_expense_amount, read_item, read_name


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

def handle_add_friend(expenses):
    name = read_name()
    if is_name_in_trip:
        print(f"{name} is in the trip already")
    else:
        expenses[name] = ""
    return
