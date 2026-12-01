# PSEB AI Web Engineering - Functions
# Q10: Average of marks
# Muhammad Shahbaz - IUB (SE 4M)

def average(marks):
    total = 0
    for mark in marks:
        total = total + mark
    return total / len(marks)

marks = [70, 65, 80, 90, 75]
print("Marks:", marks)
print("Average:", average(marks))
