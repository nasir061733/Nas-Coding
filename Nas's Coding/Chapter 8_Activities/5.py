def check_prize(number):
    if number == 1:
        print("First Prize Won")
    elif number == 2:
        print("Second Prize Won")
    else:
        print("No Prize")

n = int(input("Enter a number: "))
check_prize(n)
