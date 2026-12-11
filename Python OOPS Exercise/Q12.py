
# Create a class called Product
class Product:

    # Store the product name and price
    def __init__(self, name, price):
        self.name = name
        self.price = price

    # Display the product name and price
    def show(self):
        print(self.name, "- Rs.", self.price)


# Create a class called Cart
class Cart:

    # Create an empty dictionary to store products and quantities
    def __init__(self):
        self.items = {}

    # Add a product to the shopping cart
    def add(self, product):

        # Check if the product is already in the cart
        if product.name in self.items:

            # Increase its quantity by one
            self.items[product.name][1] += 1

        else:
            # Add a new product with quantity one
            self.items[product.name] = [product, 1]

    # Remove a product from the shopping cart
    def remove(self, name):

        # Check if the product exists in the cart
        if name in self.items:

            # Remove the product from the dictionary
            del self.items[name]
            print(name, "removed from cart")

        else:
            # Display a message if the product is not found
            print(name, "not found in cart")

    # Calculate the total price of all products
    def total(self):

        # Start the total amount from zero
        amount = 0

        # Visit each product in the cart
        for product, qty in self.items.values():

            # Multiply product price by its quantity
            amount = amount + (product.price * qty)

        # Give 10% discount if total is more than Rs. 5000
        if amount > 5000:
            print("10% Discount Applied!")
            amount = amount - (amount * 0.10)

        # Return the final amount
        return amount

    # Display all products in the cart
    def show(self):

        # Check if the cart is empty
        if not self.items:
            print("Your cart is empty")
            return

        # Display each product and its quantity
        for product, qty in self.items.values():
            print(product.name, "- Rs.", product.price, "- Quantity:", qty)


# Create Product objects
product1 = Product("Laptop", 4000)
product2 = Product("Mouse", 800)
product3 = Product("Keyboard", 1000)

# Create a Cart object
my_cart = Cart()

# Add products to the shopping cart
my_cart.add(product1)
my_cart.add(product2)
my_cart.add(product3)

# Add the same product again to increase its quantity
my_cart.add(product2)

# Display all products in the cart
print("Shopping Cart:")
my_cart.show()

# Display the final total after discount
print("\nTotal Bill:")
print("Rs.", my_cart.total())

# Remove a product from the cart
print("\nRemoving Product:")
my_cart.remove("Mouse")

# Display the updated cart
print("\nUpdated Shopping Cart:")
my_cart.show()
