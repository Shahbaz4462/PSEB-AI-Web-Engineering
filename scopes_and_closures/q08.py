# PSEB AI Web Engineering - Scopes and Closures
# Q8: Closure counter
# Muhammad Shahbaz - IUB (SE 4M)

def make_counter():
    count = 0

    def counter():
        nonlocal count
        count = count + 1
        return count

    # The returned function remembers count even after make_counter finishes
    return counter

my_counter = make_counter()
print(my_counter())
print(my_counter())
print(my_counter())

# Expected output:
# 1
# 2
# 3
