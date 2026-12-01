# PSEB AI Web Engineering - Scopes and Closures
# Q2: Reading a global variable inside a function
# Muhammad Shahbaz - IUB (SE 4M)

university = "IUB"   # global variable: created outside any function

def show_university():
    # Reading a global variable inside a function is allowed
    print("Inside function, university is:", university)

show_university()
print("Outside function, university is:", university)

# Expected output:
# Inside function, university is: IUB
# Outside function, university is: IUB
