# PSEB AI Web Engineering - OOP
# Q7: Class variable
# Muhammad Shahbaz - IUB (SE 4M)
#
# A class variable is shared by all objects of the class.
# An instance variable belongs to one object only.

class Employee:
    company = "Tech Solutions"   # class variable (shared)
    total_employees = 0          # class variable to count objects

    def __init__(self, name, salary):
        self.name = name         # instance variable
        self.salary = salary     # instance variable
        Employee.total_employees = Employee.total_employees + 1

    def show_details(self):
        print(self.name, "-", self.salary, "-", Employee.company)


if __name__ == "__main__":
    emp1 = Employee("Ali", 80000)
    emp2 = Employee("Fatima", 95000)
    emp3 = Employee("Usman", 70000)

    emp1.show_details()
    emp2.show_details()
    emp3.show_details()

    print("Total Employees:", Employee.total_employees)
