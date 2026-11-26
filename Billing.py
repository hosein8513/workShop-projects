
from Order import orders


def calculate_total():
    total = 0

    for order in orders:
        total = total + order["price"] * order["quantity"]

    return total


def calculate_discount(total):
    if total > 1000000:
        discount = total * 0.10

    else:
        discount = 0

    return discount


def print_invoice():
    total = calculate_total()
    discount = calculate_discount(total)
    final_price = total - discount

    print("========== Invoice ==========")

    for order in orders:
        print("Product:", order["product"])
        print("Quantity:", order["quantity"])

    print("----------------------")
    print("Total price:", total, "Toman")
    print("Discount:", discount, "Toman")
    print("Final price:", final_price, "Toman")
