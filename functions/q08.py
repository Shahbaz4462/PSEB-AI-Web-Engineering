# PSEB AI Web Engineering - Functions
# Q8: Reverse a string
# Muhammad Shahbaz - IUB (SE 4M)

def reverse_string(text):
    reversed_text = ""
    for letter in text:
        reversed_text = letter + reversed_text
    return reversed_text

word = input("Enter a word: ")
print("Reversed:", reverse_string(word))
