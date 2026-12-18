# Muhammad Shahbaz | IUB SE 4M | PSEB AI Web Engineering
# Python revision assignment - mixed questions
# Q1: Print numbers 1 to 5
for i in range(1, 6):
    print(i, end=" ")
print()

# Q2: Sum of a list without sum()
numbers = [4, 8, 15, 16, 23]
total = 0
for n in numbers:
    total += n
print("Sum:", total)

# Q3: Count vowels in a word
word = "Bahawalpur"
vowels = sum(1 for ch in word.lower() if ch in "aeiou")
print("Vowels in", word, "=", vowels)

# Q4: Reverse a string
print("Reverse of Python:", "Python"[::-1])

# Q5: Largest number in a list
print("Largest:", max(numbers))

# Q6: Dictionary of a student
student = {"name": "Shahbaz", "semester": 7, "cgpa": 3.5}
for key, value in student.items():
    print(key, "=", value)

# Q7: Function to check prime number
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print("17 is prime:", is_prime(17))
print("18 is prime:", is_prime(18))

# Q8: Multiplication table of 6
for i in range(1, 11):
    print(f"6 x {i} = {6 * i}")
