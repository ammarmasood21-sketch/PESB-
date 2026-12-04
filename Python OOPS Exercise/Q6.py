
# Create a class named Temperature
class Temperature:

    # Constructor: runs automatically when an object is created
    def __init__(self, celsius):

        # Create a private variable and give it an initial value
        self.__celsius = 0

        # Call the setter to check and store the starting temperature
        self.set_celsius(celsius)

    # Create a setter method to update the temperature
    def set_celsius(self, value):

        # Check if temperature is below absolute zero
        if value < -273.15:

            # Refuse the invalid temperature
            print("Invalid temperature! Below absolute zero.")

        # If temperature is valid, run this part
        else:

            # Update the private temperature variable
            self.__celsius = value

    # Create a getter method to return Celsius temperature
    def get_celsius(self):

        # Return the current private temperature
        return self.__celsius

    # Create a method to convert Celsius into Fahrenheit
    def to_fahrenheit(self):

        # Apply the Fahrenheit conversion formula
        fahrenheit = (self.__celsius * 9 / 5) + 32

        # Return the converted temperature
        return fahrenheit


# Create an object with an initial temperature of 25 Celsius
temp1 = Temperature(25)

# Display the current Celsius temperature
print("Celsius:", temp1.get_celsius())

# Display the temperature in Fahrenheit
print("Fahrenheit:", temp1.to_fahrenheit())

# Try to set an invalid temperature
temp1.set_celsius(-300)

# Display the temperature again to check the old value
print("After invalid update:", temp1.get_celsius())

# Set a new valid temperature
temp1.set_celsius(100)

# Display the updated Celsius temperature
print("Updated Celsius:", temp1.get_celsius())

# Display the updated Fahrenheit temperature
print("Updated Fahrenheit:", temp1.to_fahrenheit())
