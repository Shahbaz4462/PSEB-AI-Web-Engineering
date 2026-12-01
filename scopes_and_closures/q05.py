# PSEB AI Web Engineering - Scopes and Closures
# Q5: Nested function reading an outer variable
# Muhammad Shahbaz - IUB (SE 4M)

def outer():
    course = "Python"   # variable of the outer function

    def inner():
        # The inner function can read the outer function's variable
        print("Inner function can read course:", course)

    inner()

outer()

# Expected output:
# Inner function can read course: Python
