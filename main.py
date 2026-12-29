from trip import handle_add_expense, handle_remove_expense, handle_add_friend
from ui import handle_show_balance, menu

expenses =   {"avi":{"bus":45 , "chips":100}, 
         "dani":{"driver":150,"turtle":1000}}

def main():
    while True:
        menu()
        choice = int(input())
        if choice == 1:
            handle_add_friend(expenses)
        elif choice == 2:
            handle_add_expense(expenses)
        elif choice == 3:  
            handle_remove_expense(expenses)
        elif choice == 4:  
            handle_show_history(expenses)
        elif choice == 5:
            handle_show_total(expenses)
        elif choice == 6:
            handle_show_balance(expenses)       
        elif choice == 7:
            handle_show_settle_up(expenses)  
        elif choice == 0:
            print("Goodbye")
            break
        
        else:
            print("Invalid choice")
            