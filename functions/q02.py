# PSEB AI Web Engineering - Functions
# Q2: Add two numbers using return
# Muhammad Shahbaz - IUB (SE 4M)

def add(a, b=0):
    return a + b

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

print("Sum:", add(num1, num2))
print("Sum with one number only:", add(num1))   # b takes the default value 0
