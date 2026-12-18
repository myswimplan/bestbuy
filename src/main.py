"""Console application for the BestBuy store."""

import products
import store

MENU = """
1. List all products in store
2. Show total amount in store
3. Make an order
4. Quit"""


def list_products(store_instance):
    """Print all active products with their menu numbers."""
    for i, product in enumerate(store_instance.get_all_products(), start=1):
        print(f"{i}. ", end="")
        product.show()


def read_positive_int(prompt):
    """Ask until the user enters a strictly positive integer."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("Please enter a whole number.")
            continue
        if value <= 0:
            print("Quantity must be a positive integer.")
            continue
        return value


def add_to_basket(basket, product, quantity):
    """Add a product to the basket, merging repeated products."""
    in_basket = basket.get(product, 0)
    product.validate_purchase(in_basket + quantity)
    basket[product] = in_basket + quantity


def print_basket(basket):
    """Print the basket contents."""
    print("Basket:")
    for product, quantity in basket.items():
        print(f"  {product.get_name()} x {quantity}")


def make_order(store_instance):
    """Collect products in a basket and order them together."""
    basket = {}
    while True:
        print()
        list_products(store_instance)
        products_in_store = store_instance.get_all_products()
        choice = input(
            "Which product # do you want? (press Enter to finish) "
        ).strip()
        if not choice:
            break
        try:
            number = int(choice)
            if not 1 <= number <= len(products_in_store):
                raise ValueError("Product number does not exist")
            quantity = read_positive_int("What amount do you want? ")
            add_to_basket(basket, products_in_store[number - 1], quantity)
        except ValueError as error:
            print(f"Error: {error}")
            continue
        print_basket(basket)

    if not basket:
        print("Basket is empty. No order made.")
        return
    try:
        price = store_instance.order(list(basket.items()))
        print(f"Order made! Total payment: {price}")
    except ValueError as error:
        print(f"Error while making order: {error}")


def start(store_instance):
    """Run the main menu loop."""
    while True:
        print(MENU)
        choice = input("Please choose a number: ")

        if choice == "1":
            list_products(store_instance)
        elif choice == "2":
            print(store_instance.get_total_quantity())
        elif choice == "3":
            make_order(store_instance)
        elif choice == "4":
            break
        else:
            print("Invalid choice")


def main():
    """Set up the initial inventory and start the store."""
    product_list = [
        products.Product("MacBook Air M2", price=1450, quantity=100),
        products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
        products.Product("Google Pixel 7", price=500, quantity=250),
    ]
    start(store.Store(product_list))


if __name__ == "__main__":
    main()
