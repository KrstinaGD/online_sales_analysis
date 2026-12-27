from decimal import Decimal


class Product:
    """Proizvod s jediničnom cijenom i količinom."""

    def __init__(self, name, price, quantity):
        self.name = name.strip()
        if not self.name:
            raise ValueError("Naziv proizvoda je obavezan.")
        self.price = Decimal(str(price))
        if not self.price.is_finite() or self.price < 0:
            raise ValueError("Cijena mora biti nenegativan konačan broj.")
        self.update_quantity(quantity)

    def update_quantity(self, quantity):
        """Postavi novu raspoloživu količinu."""
        if type(quantity) is not int or quantity < 0:
            raise ValueError("Količina mora biti nenegativan cijeli broj.")
        self.quantity = quantity

    def total_value(self):
        return self.price * self.quantity

    def display_info(self):
        print(f"{self.name}: {self.price:.2f} po komadu × {self.quantity} "
              f"= {self.total_value():.2f}")
