
# Create the parent class named Employee
class Employee:

    # Constructor to receive employee name and basic salary
    def __init__(self, name, basic_salary):

        # Store employee name in an object variable
        self.name = name

        # Store basic salary in an object variable
        self.basic_salary = basic_salary

    # Create a method to return the basic salary
    def salary(self):

        # Return the employee's basic salary
        return self.basic_salary

    # Create a method to display employee details
    def show(self):

        # Display the employee's name
        print("Name:", self.name)

        # Display the salary by calling the salary method
        print("Salary: Rs.", self.salary())


# Create a child class Manager that inherits Employee
class Manager(Employee):

    # Constructor to receive name, basic salary and bonus
    def __init__(self, name, basic_salary, bonus):

        # Call the parent class constructor
        super().__init__(name, basic_salary)

        # Store the manager's bonus
        self.bonus = bonus

    # Override the parent's salary method
    def salary(self):

        # Add basic salary and bonus and return the total
        return self.basic_salary + self.bonus


# Create an Employee object
employee1 = Employee("Ali", 50000)

# Create a Manager object
manager1 = Manager("Ahmed", 80000, 20000)

# Display employee details
print("Employee Details:")
employee1.show()

# Print an empty line for separation
print()

# Display manager details using inherited show() method
print("Manager Details:")
manager1.show()
