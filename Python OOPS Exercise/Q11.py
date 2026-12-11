
# Create a class called Book
class Book:

    # Store the book title and author
    def __init__(self, title, author):
        self.title = title
        self.author = author

        # Set the book as available at the beginning
        self.issued = False

    # Display book details and its current status
    def __str__(self):

        # Check if the book is already issued
        if self.issued:
            status = "Issued"
        else:
            status = "Available"

        # Return the book title, author and status
        return self.title + " by " + self.author + " (" + status + ")"


# Create a class called Library
class Library:

    # Create an empty list to store books
    def __init__(self):
        self.books = []

    # Add a new book to the library
    def add_book(self, book):
        self.books.append(book)
        print("Book added:", book.title)

    # Find and issue a book using its title
    def issue(self, title):

        # Check each book in the library
        for book in self.books:

            # Check if the book title matches
            if book.title == title:

                # Check if the book is already issued
                if book.issued:
                    print("Sorry, this book is already issued.")
                    return

                # Mark the book as issued
                book.issued = True
                print("Book issued successfully!")
                return

        # Display a message if the book is not found
        print("Sorry, this book was not found.")


# Create a Library object
my_library = Library()

# Create three Book objects
book1 = Book("Python Basics", "John")
book2 = Book("Web Development", "Ali")
book3 = Book("Cyber Security", "Ahmed")

# Add all three books to the library
my_library.add_book(book1)
my_library.add_book(book2)
my_library.add_book(book3)

# Display all books
print("\nLibrary Books:")
for book in my_library.books:
    print(book)

# Issue a book
print("\nIssuing Books:")
my_library.issue("Python Basics")

# Try issuing the same book again
my_library.issue("Python Basics")

# Try issuing a book that does not exist
my_library.issue("Java Programming")

# Display books again to check their status
print("\nUpdated Library Books:")
for book in my_library.books:
    print(book)
