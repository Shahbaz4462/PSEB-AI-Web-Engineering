# PSEB AI Web Engineering - Scopes and Closures
# Q1: Local variable
# Muhammad Shahbaz - IUB (SE 4M)

def show_city():
    city = "Bahawalpur"   # local variable: it lives only inside this function
    print("Inside function, city is:", city)

show_city()
# print(city)   # This would give NameError: city does not exist outside the function

# Expected output:
# Inside function, city is: Bahawalpur
