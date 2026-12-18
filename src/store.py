"""Store holding a list of products."""

from products import Product


class Store:
    """A store that sells products."""

    def __init__(self, products):
        self.products = list(products)

    def add_product(self, product):
        """Add a product to the store."""
        self.products.append(product)

    def remove_product(self, product):
        """Remove a product from the store."""
        self.products.remove(product)

    def get_total_quantity(self) -> int:
        """Return the total quantity of all products."""
        return sum(product.get_quantity() for product in self.products)

    def get_all_products(self) -> list[Product]:
        """Return only the active products."""
        return [p for p in self.products if p.is_active()]

    @staticmethod
    def order(shopping_list) -> float:
        """Buy all (product, quantity) items, or none if any is invalid."""
        requested = {}
        for product, quantity in shopping_list:
            product.validate_purchase(quantity)
            requested[product] = requested.get(product, 0) + quantity
        for product, quantity in requested.items():
            product.validate_purchase(quantity)

        total = 0.0
        for product, quantity in requested.items():
            total += product.buy(quantity)
        return total
