
from Menu import menu

orders = []


def add_order():
    product = input("Enter product name: ")

    if product in menu:
        quantity = int(input("Enter quantity: "))

        order = {
            "product": product,
            "price": menu[product],
            "quantity": quantity
        }

        orders.append(order)

        print("Order added successfully!")

    else:
        print("Product not found!")


def show_orders():
    if len(orders) == 0:
        print("No orders registered!")

    else:
        print("========== Orders ==========")

        for order in orders:
            print("Product:", order["product"])
            print("Price:", order["price"])
            print("Quantity:", order["quantity"])
            print("----------------------")
