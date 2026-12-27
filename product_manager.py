from decimal import Decimal


class ProductManager:
    """Čuva proizvode i računa vrijednost inventara."""

    def __init__(self):
        self.products = []

    def add_product(self, product):
        if any(item.name.casefold() == product.name.casefold() for item in self.products):
            raise ValueError(f"Proizvod {product.name} već postoji.")
        self.products.append(product)

    def display_products(self):
        for product in self.products:
            product.display_info()

    def total_inventory_value(self):
        return sum((product.total_value() for product in self.products), Decimal("0"))

    def display_total_value(self):
        print(f"Ukupna vrijednost inventara: {self.total_inventory_value():.2f}")

    def remove_product(self, name):
        """Ukloni proizvod prema nazivu i vrati uklonjeni proizvod ili None."""
        trazeni_naziv = name.strip().casefold()
        for index, product in enumerate(self.products):
            if product.name.casefold() == trazeni_naziv:
                return self.products.pop(index)
        return None
