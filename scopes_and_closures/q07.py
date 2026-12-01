# PSEB AI Web Engineering - Scopes and Closures
# Q7: Closure that remembers a value (multiplier factory)
# Muhammad Shahbaz - IUB (SE 4M)

def make_multiplier(factor):
    def multiply(number):
        # factor is remembered from the outer function: this is a closure
        return number * factor
    return multiply

double = make_multiplier(2)
triple = make_multiplier(3)

print("Double of 7:", double(7))
print("Triple of 7:", triple(7))

# Expected output:
# Double of 7: 14
# Triple of 7: 21
