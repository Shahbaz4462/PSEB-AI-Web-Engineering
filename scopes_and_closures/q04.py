# PSEB AI Web Engineering - Scopes and Closures
# Q4: Local variable shadowing a global variable
# Muhammad Shahbaz - IUB (SE 4M)

marks = 50   # global variable

def show_marks():
    marks = 90   # local variable with the same name: it shadows (hides) the global one
    print("Inside function, marks:", marks)

show_marks()
print("Outside function, marks:", marks)   # the global variable is unchanged

# Expected output:
# Inside function, marks: 90
# Outside function, marks: 50
