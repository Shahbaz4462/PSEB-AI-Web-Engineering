# PSEB AI Web Engineering - Functions
# Q9: Sum of a list
# Muhammad Shahbaz - IUB (SE 4M)

def list_sum(numbers):
    total = 0
    for number in numbers:
        total = total + number
    return total

marks = [85, 78, 92, 88, 74]
print("Marks:", marks)
print("Total:", list_sum(marks))
