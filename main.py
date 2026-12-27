from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()
    manager.add_product(Product("Miš", "24.90", 8))
    manager.add_product(Product("Tastatura", "39.50", 6))
    manager.add_product(Product("USB kabl", "7.90", 12))
    manager.add_product(Product("Stalak", "19.00", 3))

    print("Inventar")
    manager.display_products()
    manager.display_total_value()


if __name__ == "__main__":
    main()
