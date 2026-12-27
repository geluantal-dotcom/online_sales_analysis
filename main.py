from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()

    manager.add_product(Product("Gaming Laptop", 4200, 8))
    manager.add_product(Product("Wireless Mouse", 150, 40))
    manager.add_product(Product("Mechanical Keyboard", 320, 20))
    manager.add_product(Product("4K Monitor", 1400, 12))
    manager.add_product(Product("Noise-Cancelling Headphones", 450, 18))


if __name__ == "__main__":
    main()