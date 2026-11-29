class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        if not self.is_borrowed:
            self.is_borrowed = True
            print(self.title, "borrowed successfully")
        else:
            print(self.title, "is already borrowed")

    def return_book(self):
        self.is_borrowed = False
        print(self.title, "returned successfully")


class Patron:
    def __init__(self, name, patron_id):
        self.name = name
        self.patron_id = patron_id
        self.borrowed_books = []

    def borrow_book(self, book):
        if not book.is_borrowed:
            book.borrow()
            self.borrowed_books.append(book)
        else:
            print("Book is unavailable")

    def return_book(self, book):
        if book in self.borrowed_books:
            book.return_book()
            self.borrowed_books.remove(book)


class Library:
    def __init__(self):
        self.books = []
        self.patrons = []

    def add_book(self, book):
        self.books.append(book)
        print("Book added:", book.title)

    def register_patron(self, patron):
        self.patrons.append(patron)
        print("Patron registered:", patron.name)

    def display_books(self):
        print("\nAvailable Books:")
        for book in self.books:
            if not book.is_borrowed:
                print(book.title, "-", book.author)


# Main Program

library = Library()

b1 = Book("Python Programming", "Guido")
b2 = Book("Java Programming", "James")

p1 = Patron("Rahul", 101)

library.add_book(b1)
library.add_book(b2)

library.register_patron(p1)

p1.borrow_book(b1)

library.display_books()

p1.return_book(b1)

library.display_books()
