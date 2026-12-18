# Muhammad Shahbaz | IUB SE 4M | PSEB AI Web Engineering
# Simple tests using assert - run: python tests/test_basics.py

def add(a, b):
    return a + b

def is_even(n):
    return n % 2 == 0

def grade(marks):
    if marks >= 80:
        return "A"
    if marks >= 50:
        return "Pass"
    return "Fail"

assert add(2, 3) == 5
assert add(-1, 1) == 0
assert is_even(10) is True
assert is_even(7) is False
assert grade(90) == "A"
assert grade(60) == "Pass"
assert grade(30) == "Fail"
print("All tests passed!")
