def check_reward(code):
    match code:
        case 1:
            print("You got the top reward!")
        case 2:
            print("You earned the secondary reward!")
        case _:
            print("No reward found for this code.")

value = int(input("Enter a code number: "))
check_reward(value)