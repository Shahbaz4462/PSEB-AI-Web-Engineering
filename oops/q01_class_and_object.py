# PSEB AI Web Engineering - OOP
# Q1: Class and object
# Muhammad Shahbaz - IUB (SE 4M)
#
# A class is a blueprint and an object is made from that blueprint.
# Here Student is the class, and student1 / student2 are its objects.

class Student:
    # attributes of every student
    name = ""
    roll_no = 0
    course = ""

    # method to display student details
    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll_no)
        print("Course:", self.course)
        print("--------------------")


if __name__ == "__main__":
    # creating objects of the Student class
    student1 = Student()
    student1.name = "Muhammad Shahbaz"
    student1.roll_no = 1186
    student1.course = "AI Web Engineering"

    student2 = Student()
    student2.name = "Ahmed Reyyan"
    student2.roll_no = 1024
    student2.course = "AI Web Engineering"

    student1.display()
    student2.display()
