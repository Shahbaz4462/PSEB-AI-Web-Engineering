# PSEB AI Web Engineering - Functions
# Q3: Square and cube of a number
# Muhammad Shahbaz - IUB (SE 4M)

def square(number):
    return number * number

def cube(number):
    return number * number * number

num = int(input("Enter a number: "))
print("Square of", num, "is", square(num))
print("Cube of", num, "is", cube(num))
