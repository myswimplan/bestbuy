from products import Product


class Store:
    products = []

    def __init__(self, products):
        Store.products = products

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, product):
        self.products.remove(product)

    def get_total_quantity(self) -> int:
        total_quantity = 0
        for product in self.products:
            total_quantity += product.get_quantity()
        return total_quantity

    def get_all_products(self) -> list[Product]:
        all_products = []
        for product in self.products:
            if product.is_active:
                all_products.append(product)
        return all_products

    def order(self, shopping_list) -> float:
        total = 0.0
        for product, quantity in shopping_list:
            total += product.buy(quantity)
        return total
