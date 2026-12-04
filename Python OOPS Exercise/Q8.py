
# Create the parent class named Vehicle
class Vehicle:

    # Constructor to receive vehicle name and daily rent
    def __init__(self, name, rent_per_day):

        # Store the vehicle name
        self.name = name

        # Store the rent for one day
        self.rent_per_day = rent_per_day

    # Create a method to calculate the vehicle rent
    def rent(self, days):

        # Multiply daily rent by the number of days
        total = self.rent_per_day * days

        # Check if the vehicle is rented for 7 days or more
        if days >= 7:

            # Calculate a 10 percent discount
            discount = total * 0.10

            # Subtract the discount from the total rent
            total = total - discount

        # Return the final rent
        return total


# Create a Car class that inherits Vehicle
class Car(Vehicle):

    # Create a method to calculate car rent
    def rent(self, days):

        # Get the rent calculated by the parent class
        total = super().rent(days)

        # Calculate an additional 10 percent car discount
        total = total - (total * 0.10)

        # Return the final car rent
        return total


# Create a Bike class that inherits Vehicle
class Bike(Vehicle):

    # Create a method to calculate bike rent
    def rent(self, days):

        # Get the rent calculated by the parent class
        total = super().rent(days)

        # Add Rs. 200 helmet charge
        total = total + 200

        # Return the final bike rent
        return total


# Create a car object with daily rent of Rs. 3000
car1 = Car("Toyota Corolla", 3000)

# Create a bike object with daily rent of Rs. 1000
bike1 = Bike("Honda 125", 1000)

# Calculate and display car rent for 5 days
print("Car:", car1.name)
print("Car Rent for 5 days: Rs.", car1.rent(5))

# Print an empty line
print()

# Calculate and display bike rent for 7 days
print("Bike:", bike1.name)
print("Bike Rent for 7 days: Rs.", bike1.rent(7))
