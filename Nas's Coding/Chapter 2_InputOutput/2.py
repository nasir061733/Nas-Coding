import os
os.system('cls' if os.name == 'nt' else 'clear')

def check_number(num):
    if num > 0:
        print("The number is greater than zero.")
    elif num < 0:
        print("The number is less than zero.")
    else:
        print("The number is equal to zero.")

check_number(10)
check_number(-5)
check_number(0)