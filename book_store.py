class Book:
    def __init__(self, title, author, isbn, publication_year):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.publication_year = publication_year

    def get_age(self):
        """Returns the age of the book based on the year 2026."""
        return 2026 - self.publication_year

    def get_summary(self):
        """Returns a summary of the book."""
        return f"Title: {self.title}, Author: {self.author}, Published: {self.publication_year}"


# Example usage
book = Book(
    "The Great Gatsby",
    "F. Scott Fitzgerald",
    "9780743273565",
    1925
)

print(book.get_summary())
# Output: Title: The Great Gatsby, Author: F. Scott Fitzgerald, Published: 1925

print(book.get_age())
# Output: 101