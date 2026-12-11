
# Import ABC and abstractmethod to create an abstract class
from abc import ABC, abstractmethod


# Create a parent abstract class called Shape
class Shape(ABC):

    # Create an abstract method that child classes must use
    @abstractmethod
    def describe(self):
        pass  # Leave this method empty for child classes


# Create Circle class and inherit from Shape
class Circle(Shape):

    # Store the radius when we create a Circle object
    def __init__(self, radius):
        self.radius = radius

    # Print the name of the shape
    def describe(self):
        print("This is a Circle")

    # Calculate and return the circle area
    def area(self):
        return 3.14 * self.radius * self.radius


# Create Rectangle class and inherit from Shape
class Rectangle(Shape):

    # Store the length and width
    def __init__(self, length, width):
        self.length = length
        self.width = width

    # Print the name of the shape
    def describe(self):
        print("This is a Rectangle")

    # Calculate and return the rectangle area
    def area(self):
        return self.length * self.width


# Create Triangle class and inherit from Shape
class Triangle(Shape):

    # Store the base and height
    def __init__(self, base, height):
        self.base = base
        self.height = height

    # Print the name of the shape
    def describe(self):
        print("This is a Triangle")

    # Calculate and return the triangle area
    def area(self):
        return 0.5 * self.base * self.height


# Create one object of each shape and store them in a list
shapes = [Circle(5), Rectangle(4, 6), Triangle(4, 5)]


# Start the total area from zero
total_area = 0


# Use a loop to visit each shape one by one
for shape in shapes:

    # Call describe() to print the shape name
    shape.describe()

    # Calculate the area and add it to total_area
    total_area = total_area + shape.area()


# Print the total area of all three shapes
print("Total Area:", total_area)
