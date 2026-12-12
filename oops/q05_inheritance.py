# PSEB AI Web Engineering - OOP
# Q5: Inheritance
# Muhammad Shahbaz - IUB (SE 4M)
#
# Inheritance means a child class takes the properties and methods
# of a parent class, so we do not write the same code again.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print("My name is", self.name, "and I am", self.age, "years old.")


# Student inherits from Person
class Student(Person):
    def __init__(self, name, age, roll_no, course):
        super().__init__(name, age)   # call parent constructor
        self.roll_no = roll_no
        self.course = course

    def show_student(self):
        print("Roll No:", self.roll_no)
        print("Course:", self.course)


if __name__ == "__main__":
    student = Student("Muhammad Shahbaz", 22, 1186, "AI Web Engineering")

    student.introduce()      # method from parent class
    student.show_student()   # method of child class
