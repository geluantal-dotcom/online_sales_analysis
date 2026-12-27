# Online Sales Analysis

A Python project for managing products in an online store, developed as a final project for the Introduction to Git and GitHub course at Link Academy.

## Classes

### Product (`product.py`)
Represents a product with `name`, `price` and `quantity` attributes.
- `display_info()` - displays the product information
- `update_quantity(new_quantity)` - updates the available quantity

### ProductManager (`product_manager.py`)
Manages the list of available products.
- `add_product(product)` - adds a product
- `remove_product(name)` - removes a product by name
- `display_all_products()` - displays all products
- `total_inventory_value()` - calculates the total value of the inventory

### Cart (`cart.py`)
Manages the customer's shopping cart.
- `add_product(product)` - adds a product to the cart
- `total_value()` - calculates the total amount to pay
- `display_cart()` - displays the cart contents

## How to run

```bash
py main.py