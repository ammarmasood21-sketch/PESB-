
# Create a class named Mobile
class Mobile:

    # Create a constructor to store mobile details
    def __init__(self, brand, model, price):

        # Store brand name in the object
        self.brand = brand

        # Store model name in the object
        self.model = model

        # Store mobile price in the object
        self.price = price

    # Create a method to display mobile details
    def show(self):

        # Print brand, model and price
        print(self.brand, self.model + ": Rs.", self.price)


# Create the first mobile object
mobile1 = Mobile("Samsung", "A15", 45000)

# Create the second mobile object
mobile2 = Mobile("Apple", "iPhone 13", 150000)

# Create the third mobile object
mobile3 = Mobile("Infinix", "Hot 40", 35000)


# Display details of all three mobiles
mobile1.show()
mobile2.show()
mobile3.show()
