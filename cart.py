from decimal import Decimal

from product import Product


class Cart:
    """Čuva zasebne stavke korpe s količinama za kupovinu."""

    def __init__(self):
        self.cart_items = []

    def add_product(self, product, quantity=1):
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Količina za kupovinu mora biti pozitivan cijeli broj.")
        for item in self.cart_items:
            if item.name.casefold() == product.name.casefold():
                combined = item.quantity + quantity
                if combined > product.quantity:
                    raise ValueError("Nema dovoljno proizvoda na stanju.")
                item.update_quantity(combined)
                return
        if quantity > product.quantity:
            raise ValueError("Nema dovoljno proizvoda na stanju.")
        self.cart_items.append(Product(product.name, product.price, quantity))

    def total_value(self):
        return sum((item.total_value() for item in self.cart_items), Decimal("0"))

    def display_items(self):
        for item in self.cart_items:
            item.display_info()
