from random import sample

from cart import Cart
from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()
    manager.add_product(Product("Miš", "24.90", 8))
    manager.add_product(Product("Tastatura", "39.50", 6))
    manager.add_product(Product("USB kabl", "7.90", 12))
    manager.add_product(Product("Stalak", "19.00", 3))

    cart = Cart()
    for product in sample(manager.products, k=3):
        cart.add_product(product)

    print("Sadržaj korpe")
    cart.display_items()
    print(f"Ukupno za naplatu: {cart.total_value():.2f}")


if __name__ == "__main__":
    main()
