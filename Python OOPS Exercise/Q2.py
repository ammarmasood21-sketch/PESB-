
# Create a class named Rectangle
class Rectangle:

    # Create a constructor to store length and width
    def __init__(self, length, width):

        # Store length in the object
        self.length = length

        # Store width in the object
        self.width = width

    # Method to calculate area
    def area(self):

        # Multiply length by width
        return self.length * self.width

    # Method to calculate perimeter
    def perimeter(self):

        # Add length and width, then multiply by 2
        return 2 * (self.length + self.width)

    # Method to check if rectangle is a square
    def is_square(self):

        # Check if length and width are equal
        return self.length == self.width


# Create first rectangle object
rectangle1 = Rectangle(10, 4)

# Create second rectangle object
rectangle2 = Rectangle(5, 5)


# Display first rectangle details
print("Rectangle 1")
print("Area:", rectangle1.area())
print("Perimeter:", rectangle1.perimeter())
print("Is Square:", rectangle1.is_square())


# Display second rectangle details
print("\nRectangle 2")
print("Area:", rectangle2.area())
print("Perimeter:", rectangle2.perimeter())
print("Is Square:", rectangle2.is_square())
