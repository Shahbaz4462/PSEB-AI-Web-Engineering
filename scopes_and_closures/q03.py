# PSEB AI Web Engineering - Scopes and Closures
# Q3: Modifying a global variable with global
# Muhammad Shahbaz - IUB (SE 4M)

visits = 0   # global counter

def add_visit():
    global visits   # tell Python we mean the global variable, not a new local one
    visits = visits + 1
    print("Visits so far:", visits)

add_visit()
add_visit()
add_visit()
print("Final visits:", visits)

# Expected output:
# Visits so far: 1
# Visits so far: 2
# Visits so far: 3
# Final visits: 3
