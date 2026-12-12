# PSEB AI Web Engineering - OOP
# Q3: Methods in a class
# Muhammad Shahbaz - IUB (SE 4M)
#
# Methods are functions written inside a class.
# They define what an object can do.

class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            return "Cannot divide by zero"
        return a / b


if __name__ == "__main__":
    calc = Calculator()

    print("10 + 5 =", calc.add(10, 5))
    print("10 - 5 =", calc.subtract(10, 5))
    print("10 x 5 =", calc.multiply(10, 5))
    print("10 / 5 =", calc.divide(10, 5))
    print("10 / 0 =", calc.divide(10, 0))
