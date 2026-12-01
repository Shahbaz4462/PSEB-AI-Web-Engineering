# PSEB AI Web Engineering - Functions
# Q11: Celsius to Fahrenheit
# Muhammad Shahbaz - IUB (SE 4M)

def celsius_to_fahrenheit(celsius):
    return (celsius * 9 / 5) + 32

temp = float(input("Enter temperature in Celsius: "))
print("Fahrenheit:", celsius_to_fahrenheit(temp))
