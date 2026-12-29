from trip import handle_add_expense, handle_remove_expense, handle_add_friend
<<<<<<< HEAD
from ui import handle_show_balance, menu, show_total_expenses
=======
from ui import menu, show_expenses
>>>>>>> b1d8f63b46a6dd04345c00c7995fd0c3e01c0c67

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
            show_expenses(expenses)
        elif choice == 5:
            show_total_expenses(expenses)
        elif choice == 6:
            handle_show_balance(expenses)       
        elif choice == 7:
            handle_show_settle_up(expenses)  
        elif choice == 0:
            print("Goodbye")
            break
        
        else:
            print("Invalid choice")
            