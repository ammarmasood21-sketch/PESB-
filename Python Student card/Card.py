
# Store the names of all subjects in a tuple
SUBJECTS = ("English", "Maths", "Computer")


# Function to get marks of one subject
def get_marks(subject):

    # Keep asking until the user enters valid marks
    while True:

        # Take marks from the user
        try:
            marks = int(input(subject + " marks: "))

            # Check if marks are between 0 and 100
            if marks >= 0 and marks <= 100:
                return marks

            # Show a message if marks are out of range
            else:
                print("Invalid marks, try again")

        # Handle letters or other invalid input
        except ValueError:
            print("Invalid marks, try again")


# Function to calculate total, percentage and grade
def calculate_result(marks):

    # Add all subject marks
    total = sum(marks)

    # Calculate percentage out of 300
    percentage = (total / 300) * 100

    # Round percentage to 2 decimal places
    percentage = round(percentage, 2)

    # Check grade according to percentage
    if percentage >= 80:
        grade = "A"

    elif percentage >= 70:
        grade = "B"

    elif percentage >= 60:
        grade = "C"

    elif percentage >= 50:
        grade = "D"

    else:
        grade = "F"

    # Return all three results in a tuple
    return total, percentage, grade


# Function to print one student's report card
def print_report(name, marks):

    # Get total, percentage and grade from the function
    total, percentage, grade = calculate_result(marks)

    # Check whether the student passed or failed
    if grade == "F":
        result = "Fail"
    else:
        result = "Pass"

    # Print the report card heading
    print("\n------ Report Card ------")

    # Print the student's name
    print("Name:", name)

    # Print each subject with its marks
    for subject, mark in zip(SUBJECTS, marks):
        print(subject, "   ", mark)

    # Print total and percentage
    print("Total:", total, "  Percentage:", percentage, "%")

    # Print grade and final result
    print("Grade:", grade, "  Result:", result)


# Function to find the class topper
def find_topper(students):

    # Start with the first student's percentage
    topper_name = students[0][0]
    topper_percentage = calculate_result(students[0][1])[1]

    # Check every student in the list
    for name, marks in students:

        # Calculate the current student's percentage
        total, percentage, grade = calculate_result(marks)

        # Compare percentage with the current topper
        if percentage > topper_percentage:

            # Update topper's name
            topper_name = name

            # Update topper's percentage
            topper_percentage = percentage

    # Return topper's name and percentage
    return topper_name, topper_percentage


# Main program starts here

# Create an empty list to store all students
students = []

# Ask how many students are in the class
number = int(input("How many students? "))

# Repeat the process for every student
for i in range(number):

    # Ask for the student's name
    name = input("\nStudent " + str(i + 1) + " name: ")

    # Convert the name into title case
    name = name.title()

    # Create an empty list for subject marks
    marks = []

    # Ask for marks in every subject
    for subject in SUBJECTS:

        # Get valid marks and add them to the list
        marks.append(get_marks(subject))

    # Store name and marks together as a tuple
    students.append((name, tuple(marks)))


# Print the report card of every student
for name, marks in students:

    # Call the report function
    print_report(name, marks)


# Find the class topper
topper_name, topper_percentage = find_topper(students)

# Print the topper's details
print("\nTopper:", topper_name, "(" + str(topper_percentage) + "%)")


# Calculate the total percentage of all students
total_percentage = 0

# Loop through every student
for name, marks in students:

    # Get the student's percentage
    total, percentage, grade = calculate_result(marks)

    # Add percentage to the class total
    total_percentage = total_percentage + percentage

# Calculate the class average
average = total_percentage / len(students)

# Round the average to 2 decimal places
average = round(average, 2)

# Print the class average
print("Class average:", average, "%")
