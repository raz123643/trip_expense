
def read_name():
    name = "1"
    while name.isdigit():
        name = input("Name: ")
    return name.capitalize().strip()

def read_expense_amount():
    expense = ""
    while not expense.isdigit():
        expense = input("Expense amount: (a whole number)")
    return int(expense)

def read_item():
    item = ""
    while item == "":
        item = input("For what item? ")
    return item.lower().strip()


def total_expenses(expenses:dict) -> int:
    expense_sum = 0
    for name in expenses:
        for expense in expenses[name]:
            expense_sum += expenses[name][expense] 
    return expense_sum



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
    expenses[name][item] = price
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
        expenses[name] = {}
        print(f"{name} added. ")



def is_name_in_trip(name:str , expenses:dict):
    return name in expenses

def remove_expense(expenses:dict, name:str, item:str) -> None:
    del expenses[name][item] 



def sum_per_person(expenses:dict, name:str) ->int:
    sum = 0
    for item , expense in expenses[name].items():
        sum += expense
    return sum

def settel(expenses:dict) -> int:
    for name in expenses:
        pass