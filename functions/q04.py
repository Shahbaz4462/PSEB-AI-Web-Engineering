# PSEB AI Web Engineering - Functions
# Q4: Check even or odd
# Muhammad Shahbaz - IUB (SE 4M)

def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"

num = int(input("Enter a number: "))
print(num, "is", check_even_odd(num))
