# PSEB AI Web Engineering - Modules
# Calculator module
# Muhammad Shahbaz - IUB (SE 4M)
#
# A module is simply a Python file containing functions
# that other files can import and reuse.

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b
