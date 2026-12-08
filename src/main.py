import products
import store

# setup initial stock of inventory
product_list = [
    products.Product("MacBook Air M2", price=1450, quantity=100),
    products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
    products.Product("Google Pixel 7", price=500, quantity=250),
]
best_buy = store.Store(product_list)


def start(store_instance):
    while True:
        print("\n1. List all products in store")
        print("2. Show total amount in store")
        print("3. Make an order")
        print("4. Quit")
        choice = input("Please choose a number: ")

        if choice == "1":
            print(store_instance.get_all_products())
        elif choice == "2":
            print(store_instance.get_total_quantity())
        elif choice == "3":
            products_in_store = store_instance.get_all_products()
            for i, product in enumerate( products_in_store, start=1):
                print(f"{i}. {product}")

            try:
                number = int(input("Which product # do you want?  "))
                quantity = int(input("What amount do you want? "))
                if not 1 <= number <= len( products_in_store):
                    product =  products_in_store[number - 1]
                    price = store_instance.order([(product, quantity)])
                    print(f"Order made! Total payment: {price}")
            except Exception as e:
                print(f"Error while making order: {e}")
        elif choice == "4":
            break
        else:
            print("Invalid choice")
