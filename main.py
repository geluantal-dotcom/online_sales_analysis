from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()

    manager.add_product(Product("Laptop", 3500, 10))
    manager.add_product(Product("Mouse", 120, 50))
    manager.add_product(Product("Keyboard", 250, 30))
    manager.add_product(Product("Monitor", 900, 15))
    manager.add_product(Product("Headphones", 300, 25))

    print("Available products:")
    manager.display_all_products()
    print(f"\nTotal inventory value: {manager.total_inventory_value():.2f} RON")


if __name__ == "__main__":
    main()