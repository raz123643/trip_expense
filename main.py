
from display import menu

def main():
    while True:
        menu()
        choice = int(input())
        if choice == 1:
            handle_users()
        elif choice == 2:
            handle_expense()
        #elif choice == 3:  
        #    handle_payments_hostory       
        elif choice == 0:
            print("Goodbye")
            break
        else:
            print("Invalid choice")
            