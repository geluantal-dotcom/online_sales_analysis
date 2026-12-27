import random

from product import Product
from product_manager import ProductManager
from cart import Cart


def main():
    manager = ProductManager()

    manager.add_product(Product("Gaming Laptop", 4200, 8))
    manager.add_product(Product("Wireless Mouse", 150, 40))
    manager.add_product(Product("Mechanical Keyboard", 320, 20))
    manager.add_product(Product("4K Monitor", 1400, 12))
    manager.add_product(Product("Noise-Cancelling Headphones", 450, 18))

    cart = Cart()
    selected_products = random.sample(manager.products, 3)
    for product in selected_products:
        cart.add_product(product)

    print()
    cart.display_cart()
    print(f"Total amount to pay: {cart.total_value():.2f} RON")


if __name__ == "__main__":
    main()