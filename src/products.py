"""Product model for the BestBuy store."""


class Product:
    """A product with a name, price and stock quantity."""

    def __init__(self, name, price, quantity):
        if not name:
            raise ValueError("Name needs to be set")
        if price is None or price < 0:
            raise ValueError("Price must not be negative")
        if quantity is None or quantity < 0:
            raise ValueError("Quantity must not be negative")
        self.name = name
        self.price = price
        self.quantity = quantity
        self.active = quantity > 0

    def get_quantity(self) -> int:
        """Return the quantity in stock."""
        return self.quantity

    def get_price(self) -> int:
        """Return the unit price."""
        return self.price

    def get_name(self) -> str:
        """Return the product name."""
        return self.name

    def is_active(self) -> bool:
        """Return True if the product can be sold."""
        return self.active

    def set_quantity(self, quantity):
        """Set the stock quantity; deactivate the product at zero."""
        self.quantity = quantity
        if self.quantity == 0:
            self.deactivate()

    def set_price(self, price):
        """Set the unit price."""
        self.price = price

    def activate(self):
        """Mark the product as active."""
        self.active = True

    def deactivate(self):
        """Mark the product as inactive."""
        self.active = False

    def show(self):
        """Print the product details."""
        print(f"{self.name}, Price:{self.price}, Quantity:{self.quantity}")

    def validate_purchase(self, quantity):
        """Raise ValueError if `quantity` cannot be bought right now."""
        if isinstance(quantity, bool) or not isinstance(quantity, int):
            raise ValueError("Quantity must be a positive integer")
        if quantity <= 0:
            raise ValueError("Quantity must be a positive integer")
        if not self.is_active():
            raise ValueError(f"{self.name} is out of stock")
        if self.quantity < quantity:
            raise ValueError(
                f"Not enough in store. Available: {self.quantity}"
            )

    def buy(self, quantity) -> float:
        """Buy `quantity` items and return the total price."""
        self.validate_purchase(quantity)
        self.set_quantity(self.quantity - quantity)
        return float(self.price * quantity)
