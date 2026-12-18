# Muhammad Shahbaz | IUB SE 4M | PSEB AI Web Engineering
# List comprehensions practice
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares = [n * n for n in numbers]
evens = [n for n in numbers if n % 2 == 0]
names = ["ali", "fatima", "ahmed"]
upper_names = [name.upper() for name in names]
marks = [45, 78, 92, 33, 67]
passed = [m for m in marks if m >= 50]
print("Squares:", squares)
print("Evens:", evens)
print("Upper names:", upper_names)
print("Passed marks:", passed)
