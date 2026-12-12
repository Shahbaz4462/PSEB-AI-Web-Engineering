# PSEB AI Web Engineering - OOP
# Q10: Mini project - Library management
# Muhammad Shahbaz - IUB (SE 4M)
#
# A small library system using two classes:
# Book stores one book, Library manages a list of Book objects.

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print("Added:", book.title)

    def search_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                status = "Available" if book.is_available else "Issued"
                print("Found:", book.title, "by", book.author, "-", status)
                return book
        print("Book not found:", title)
        return None

    def issue_book(self, title):
        book = self.search_book(title)
        if book is not None:
            if book.is_available:
                book.is_available = False
                print("Issued:", book.title)
            else:
                print("Already issued:", book.title)

    def return_book(self, title):
        book = self.search_book(title)
        if book is not None:
            book.is_available = True
            print("Returned:", book.title)

    def list_books(self):
        print("---- Library Books ----")
        for book in self.books:
            status = "Available" if book.is_available else "Issued"
            print(book.title, "by", book.author, "-", status)


if __name__ == "__main__":
    library = Library()

    library.add_book(Book("Python Basics", "John Smith"))
    library.add_book(Book("Machine Learning", "Sara Khan"))
    library.add_book(Book("Web Development", "Ali Raza"))

    print()
    library.list_books()

    print()
    library.issue_book("Python Basics")
    library.issue_book("Python Basics")   # already issued
    library.search_book("Machine Learning")
    library.search_book("Data Science")    # not in library

    print()
    library.return_book("Python Basics")

    print()
    library.list_books()
