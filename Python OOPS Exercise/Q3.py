
# Create a class named Student
class Student:

    # Create a constructor to store student details
    def __init__(self, name, marks):

        # Store student name
        self.name = name

        # Store student's marks
        self.marks = marks

    # Method to calculate average marks
    def average(self):

        # Add all marks and divide by total subjects
        return sum(self.marks) / len(self.marks)

    # Method to calculate student's grade
    def grade(self):

        # Get average marks by calling average()
        avg = self.average()

        # Check grade according to average marks
        if avg >= 80:
            return "A"

        elif avg >= 70:
            return "B"

        elif avg >= 60:
            return "C"

        else:
            return "F"

    # Method to display student report
    def report(self):

        # Get average marks
        avg = self.average()

        # Get student's grade
        student_grade = self.grade()

        # Print student report
        print("Student Name:", self.name)
        print("Average Marks:", round(avg, 2))
        print("Grade:", student_grade)


# Create first student object
student1 = Student("Ali", [85, 90, 80])

# Create second student object
student2 = Student("Sara", [72, 75, 78])

# Create third student object
student3 = Student("Ahmed", [45, 55, 50])


# Display reports of all students
student1.report()

print()

student2.report()

print()

student3.report()
