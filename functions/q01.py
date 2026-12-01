# PSEB AI Web Engineering - Functions
# Q1: Greet a student (default argument)
# Muhammad Shahbaz - IUB (SE 4M)

def greet_student(name, course="Python"):
    print("Welcome,", name + "!")
    print("Your course is:", course)

student_name = input("Enter your name: ")
greet_student(student_name)   # course uses the default value
greet_student(student_name, "AI Web Engineering")
