
# Create a class called Battery
class Battery:

    # Set the battery charge to 100 when an object is created
    def __init__(self):
        self.charge = 100

    # This method reduces battery charge according to usage hours
    def use(self, hours):
        self.charge = self.charge - (hours * 20)

        # If battery charge goes below zero, set it to zero
        if self.charge < 0:
            self.charge = 0

    # This method charges the battery back to 100
    def recharge(self):
        self.charge = 100


# Create a class called Laptop
class Laptop:

    # Create a Battery object inside the Laptop
    def __init__(self):
        self.battery = Battery()

    # This method uses the laptop for given hours
    def work(self, hours):

        # Reduce battery charge according to working hours
        self.battery.use(hours)

        # Display the remaining battery charge
        print("Battery Charge:", self.battery.charge, "%")

        # Warn the user if battery is below 20%
        if self.battery.charge < 20:
            print("Warning: Battery is low! Please charge your laptop.")

    # This method recharges the laptop battery
    def plug_in(self):
        self.battery.recharge()
        print("Laptop is fully charged!")


# Create a Laptop object
my_laptop = Laptop()

# Use the laptop for 2 hours
my_laptop.work(2)

# Use the laptop for another 2 hours
my_laptop.work(2)

# Connect the laptop to the charger
my_laptop.plug_in()
