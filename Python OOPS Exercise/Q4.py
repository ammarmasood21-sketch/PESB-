
# Create a class named Student
class Student:

    # Class variable to count students
    count = 0

    # Constructor runs when a new object is created
    def __init__(self, name):

        # Store student name
        self.name = name

        # Increase count by 1 for every new object
        Student.count = Student.count + 1


# Create first student object
student1 = Student("Ali")

# Create second student object
student2 = Student("Sara")

# Create third student object
student3 = Student("Ahmed")


# Print total number of students
print("Total students:", Student.count)
