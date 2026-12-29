def handle_add_expense(expenses:dict):
    name = input("Who paid?")
    if not is_name_in_trip(name, expenses):
        print("Name not found")
        return
    item = read_item()
    price = read_expense_amount()
    dict[name][item] = price
    print("Expense added")
    return
#               זו ה צורה של המילון: )(דוגמא)
# dict =   {"avi":{"bus":45 , "chips":100}, 
#          "dani":{"driver":150,"turtle":1000}}

def is_name_in_trip(name:str , expenses:dict):
    for key in expenses:
        if key == name:
            return True
    return False