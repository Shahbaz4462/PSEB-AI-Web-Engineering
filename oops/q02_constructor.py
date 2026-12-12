# PSEB AI Web Engineering - OOP
# Q2: Constructor (__init__)
# Muhammad Shahbaz - IUB (SE 4M)
#
# __init__ is a special method called automatically when an object
# is created. It is used to give starting values to the object.

class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def show_details(self):
        print("Title:", self.title)
        print("Author:", self.author)
        print("Price: Rs.", self.price)
        print("--------------------")


if __name__ == "__main__":
    # values are passed at the time of creating the object
    book1 = Book("Python Basics", "John Smith", 1200)
    book2 = Book("Machine Learning", "Sara Khan", 2500)

    book1.show_details()
    book2.show_details()
