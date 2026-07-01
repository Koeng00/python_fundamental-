from statistics import quantiles

menu = {
    1: {'name': 'Bread', 'price': 2.5},
    2: {'name': 'Milk', 'price': 3.0},
    3: {'name': 'Eggs', 'price': 4.0},
    4: {'name': 'Cheese', 'price': 5.0},
}

def display_menu():
    print('Menu: ')
    for item_id, item_info in menu.items():
        print(f"{item_id}. {item_info['name']} - ${item_info['price']:.2f}")


def calculate_total(cart):
    total = sum(item['price'] * item['quantity'] for item in cart.values() )

    if total > 100:
        discount = 0.1
        discount_message = "10% discount applied"
    elif total > 50:
        discount = 0.05
        discount_message = "5% discount applied"
    else:
        discount = 0.0
        discount_message = "No discount applied"

    # discount_in_dollar = total * discount
    # discounted_total = total - discount_in_dollar
    discounted_total = total * (1 - discount)

    return discounted_total, discount_message

def main():
    cart = {}
    item_number = 0
    quantity = 0
    while True:
        display_menu()

        try:
            item_number = int(input("Enter a item number: "))
            if item_number not in menu:
                print("Invalid item number. Please try again.")
                continue
        except ValueError:
            print("Invalid input. Please enter a number.")

        # Get quantity
        try:
            quantity = int(input("Quantity: "))
            if quantity <= 0:
                print("Quantity cannot be less than zero.")
                continue
        except ValueError:
            print("Invalid input. Please enter a number.")

        # Add item to card
        item = menu[item_number]
        if item_number in cart:
            cart[item_number]['quantity'] += quantity
        else:
            cart[item_number] = {
                "name": item["name"],
                "price": item["price"],
                "quantity": quantity
            }


        # asking for add more item
        while True:
            add_more = input("Add more? (y/n): ").lower()
            if add_more in ["y", "n", "yes", "no"]:
                break
            else:
                print("Invalid input. Please enter 'y' or 'n'.")

        if add_more == "n" or add_more == "no":
            break

    # Calculate total and apply discount
    discounted_total, discount_message = calculate_total(cart=cart)
    print("\nYour cart:")
    for item in cart.values():
        print(f"{item['name']} x ${item['quantity']} = ${item['price'] * item['quantity']:.2f}")

    print(f"\nTotal: {discounted_total:.2f}$ ({discount_message})")

if __name__ == '__main__':
    main()