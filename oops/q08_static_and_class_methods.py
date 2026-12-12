# PSEB AI Web Engineering - OOP
# Q8: Static method and class method
# Muhammad Shahbaz - IUB (SE 4M)
#
# @staticmethod: a method that does not need object or class data.
# @classmethod: a method that works with the class (cls) and is
# often used as another way to create objects.

class MathHelper:
    @staticmethod
    def square(number):
        return number * number

    @staticmethod
    def is_even(number):
        return number % 2 == 0


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # create a Person object from birth year
    @classmethod
    def from_birth_year(cls, name, birth_year):
        current_year = 2026
        age = current_year - birth_year
        return cls(name, age)

    def show_details(self):
        print(self.name, "is", self.age, "years old.")


if __name__ == "__main__":
    # static methods are called with the class name, no object needed
    print("Square of 6:", MathHelper.square(6))
    print("Is 10 even?", MathHelper.is_even(10))
    print("Is 7 even?", MathHelper.is_even(7))

    person = Person.from_birth_year("Muhammad Shahbaz", 2004)
    person.show_details()
