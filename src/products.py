class Product:

    def __init__(self, name, price, quantity):

        if not name:
            raise ValueError("Name darf nicht leer sein.")
        if price is None or price < 0:
            raise ValueError("Preis muss gesetzt und darf nicht negativ sein.")
        if quantity is None or quantity < 0:
            raise ValueError("Menge muss gesetzt und darf nicht negativ sein.")
        self.name = name
        self.price = price
        self.quantity = quantity
        self.active = True

    def get_quantity(self) -> int:
        return self.quantity

    def get_price(self) -> int:
        return self.price

    def get_name(self) -> str:
        return self.name

    def is_active(self) -> bool:
        return self.active

    def set_quantity(self, quantity):
        self.quantity = quantity
        if self.quantity == 0:
            self.deactivate()

    def set_price(self, price):
        self.price = price

    def activate(self):
        self.active = True

    def deactivate(self):
        self.active = False

    def show(self):
        print(f"{self.name}, Price:{self.price}, Quantity:{self.quantity}")

    def buy(self, quantity) -> float:
        if self.is_active():
            if self.quantity >= quantity:
                self.set_quantity(self.quantity - quantity)
                return float(self.price * quantity)
            else:
                raise ValueError(f"Nicht genug im Lager. Vorhanden: {self.quantity}")

        else:
            raise ValueError("Produkt nicht aktiv")
