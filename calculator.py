# importing math library
import math
# main variables
memory = None
current_result = None
# defining functions to show different messages
def show_greet():
    print("  _____________________________________________",'\n',"|   __________________________   |            |",'\n',
          "|  |                          |  |   simple   |",'\n',"|  | ////// Hello User ////// |  | calculator |",'\n',
          "|  |__________________________|  |  -- HD --  |",'\n',"|________________________________|____________|",'\n',
          "|  ____   ____   ____  |  ____   ____   ____  |",'\n',"| | 7  | | 8  | | 9  | | | /  | | AC | | ON | |",'\n',
          "| |____| |____| |____| | |____| |____| |____| |",'\n',"|  ____   ____   ____  |  ____   ____   ____  |",'\n',
          "| | 4  | | 5  | | 6  | | | *  | | %  | |OFF | |",'\n',"| |____| |____| |____| | |____| |____| |____| |",'\n',
          "|  ____   ____   ____  |  ____   ____   ____  |",'\n',"| | 1  | | 2  | | 3  | | | +  | | -  | | M- | |",'\n',
          "| |____| |____| |____| | |    | |____| |____| |",'\n',"|  ____   ____   ____  | |    |  ____   ____  |",'\n',
          "| | 0  | | 00 | | .  | | |    | | =  | | M+ | |",'\n',"| |____| |____| |____| | |____| |____| |____| |",'\n',
          "|_____________________________________________|",'\n','\n',"Hello User. I welcome you to this simple, early estage calculator.",
          '\n',"I hope for you to enjoy your time here and get your ideal result.")
def show_menu():
    print('\n','\t',"enter - 1 - to do a calculation",
          '\n','\t',"enter - 2 - to save the current result in memory",
          '\n','\t',"enter - 3 - to show the saved result in memory",
          '\n','\t',"enter - 4 - to empty the memory",
          '\n','\t',"enter - 0 - to exit",'\n')
def show_calc():
    print('\n',"Choose your operation:"
          '\n','\t',"- + - addition",
          '\n','\t',"- - - subtraction",
          '\n','\t',"- * - multiplication",
          '\n','\t',"- / - division",
          '\n','\t',"- % - percentage",
          '\n','\t',"- r - square root",'\n')
# defining a function to do one of the 6 core functions
def calculate(option):
    global current_result
    try:
        if option == "r":
            num = float(input("Enter a number: "))
            if num < 0:
                print("Cannot take square root of a negative number. Please try again.")
                return
            else:
                current_result = math.sqrt(num)
        else:
            a = float(input("Enter the first number: "))
            b = float(input("Enter the second number: "))
            if option == "+":
                current_result = a+b
            elif option == "-":
                current_result = a-b
            elif option == "*":
                current_result = a*b
            elif option == "/":
                if b == 0:
                    print("Devision by zero is invalid! Please try again.")
                    return
                current_result = a/b
            elif option == "%":
                current_result = (a/100)*b
            else:
                print("Invalid operation! Please try again.")
                return
        print("Result:",current_result)
        return
    except ValueError:
        print("Invalid number input! Please try agian")
        return
# main part of the calculator
show_greet()
while True:
    show_menu()
    choice = input("What do you want to do? ")
    if choice == "1":
        show_calc()
        calculate(input("What is your operation? "))
    elif choice == "2":
        if current_result is None:
            print("There is no result to save.")
        else:
            memory = current_result
            print("Result saved in memory.")
    elif choice == "3":
        if memory is None:
            print("Memory is empty.")
        else:
            print("The Result in memory:",memory)
    elif choice == "4":
        memory = None
        print("Memory cleared.")
    elif choice == "0":
        print("Thank you for using this calculator. Goodbye and have a good day.")
        break
    else:
        print("Invalid choice. Please try again.")