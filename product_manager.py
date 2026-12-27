class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, name):
        for product in self.products:
            if product.name.lower() == name.lower():
                self.products.remove(product)
                print(f"Product '{name}' removed.")
                return
        print(f"Product '{name}' not found.")

    def display_all_products(self):
        if not self.products:
            print("No products available.")
            return
        for product in self.products:
            product.display_info()

    def total_inventory_value(self):
        return sum(product.price * product.quantity for product in self.products)