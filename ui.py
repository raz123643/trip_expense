def read_name():
    name = ""
    while name.isdigit:
        name = input("Name:")
    return name

def read_expense_amount():
    expense = ""
    while not expense.isdigit:
        expense = input("Expense amount:")
    return int(expense)

def read_item():
    item = ""
    while item == "":
        item = input("For what item?")
    return item
