import products
import store

# setup initial stock of inventory
product_list = [
    products.Product("MacBook Air M2", price=1450, quantity=100),
    products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
    products.Product("Google Pixel 7", price=500, quantity=250),
]
best_buy = store.Store(product_list)

MENU = """
1. List all products in store
2. Show total amount in store
3. Make an order
4. Quit"""


def list_products(store_instance):
    for i, product in enumerate(store_instance.get_all_products(), start=1):
        print(f"{i}. ", end="")
        product.show()


def make_order(store_instance):
    list_products(store_instance)
    products_in_store = store_instance.get_all_products()
    try:
        number = int(input("Which product # do you want? "))
        quantity = int(input("What amount do you want? "))
        if not 1 <= number <= len(products_in_store):
            raise ValueError("Product number does not exist")
        price = store_instance.order([(products_in_store[number - 1], quantity)])
        print(f"Order made! Total payment: {price}")
    except Exception as e:
        print(f"Error while making order: {e}")


def start(store_instance):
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


if __name__ == "__main__":
    start(best_buy)
