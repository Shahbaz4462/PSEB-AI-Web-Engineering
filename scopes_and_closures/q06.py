# PSEB AI Web Engineering - Scopes and Closures
# Q6: Changing an outer variable with nonlocal
# Muhammad Shahbaz - IUB (SE 4M)

def make_counter():
    count = 0   # this variable belongs to make_counter

    def increase():
        nonlocal count   # change the outer function's variable, not a new local one
        count = count + 1
        print("Count:", count)

    increase()
    increase()
    increase()

make_counter()

# Expected output:
# Count: 1
# Count: 2
# Count: 3
