# Muhammad Shahbaz | IUB SE 4M | PSEB AI Web Engineering
# Q6: Convert text to number safely (ValueError)
def to_number(text):
    try:
        return int(text)
    except ValueError:
        return "Not a valid number"

print(to_number("42"))
print(to_number("abc"))
