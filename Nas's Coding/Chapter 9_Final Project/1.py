items = {
    1: {"name": "Soda", "price": 2.5, "stock": 10},
    2: {"name": "Chips", "price": 1.5, "stock": 10},
    3: {"name": "Chocolate", "price": 3.0, "stock": 10},
    4: {"name": "Water", "price": 1.0, "stock": 10}
    }


def print_header():
    print("\n" + "=" * 50)
    print("WELCOME TO ANBILIBABOL VENDING MACHINE".center(50))
    print("=" * 50)
def show_items():
    print("\nAvailable Items:")
    for num, item in items.items():
        print(f"{num}. {item['name']} - ${item['price']:.2f} (Stock: {item['stock']})")

def main():
    while True:
        print_header()
        show_items()

        choice = input("\nEnter item number (or 'exit'): ").strip().lower()

        if choice == "exit":
            print("\nCOME AGAIN IN ANBILIBABOL VENDING MACHINE!")
            break

        if not choice.isdigit() or int(choice) not in items:
            print("\n" + "-" * 50)
            print("Invalid choice. Try again.")
            continue

        item = items[int(choice)]

        if item["stock"] == 0:
            print("\n" + "-" * 50)
            print("Sorry, this item is out of stock.")
            continue

        print("\n" + "-" * 50)
        print(f"{item['name']} costs ${item['price']:.2f}")

        try:
            money_input = input("Insert money: $").strip()
            money = float(money_input)
        except ValueError:
            print("\n" + "-" * 50)
            print("Please insert a valid amount.")
            continue

        if money < item["price"]:
            print("\n" + "-" * 50)
            print("Not enough money. Money returned.")
            continue

        item["stock"] -= 1
        change = round(money - item["price"], 2)

        print("\n" + "-" * 50)
        print(f"Payment accepted. Change: ${change:.2f}")
        print(f"Enjoy your {item['name']}!")
        print("-" * 50)

try:
    main()
except KeyboardInterrupt:
    print("\n\nSession ended. Goodbye!")
