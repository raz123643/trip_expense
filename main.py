from trip import handle_add_expense, handle_remove_expense, handle_add_friend
from ui import handle_show_balance, menu, show_balance, show_settle_up, show_total_expenses, show_expenses


expenses =   {"avi":{"bus":45 , "chips":100}, 
         "dani":{"driver":150,"turtle":1000}}

def main():
    expenses = {}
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
            show_balance(expenses)       
        elif choice == 7:
            show_settle_up(expenses)  
        elif choice == 0:
            print("Goodbye")
            break
        
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()