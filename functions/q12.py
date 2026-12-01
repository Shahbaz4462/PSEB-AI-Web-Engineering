# PSEB AI Web Engineering - Functions
# Q12: Palindrome checker
# Muhammad Shahbaz - IUB (SE 4M)

def is_palindrome(word):
    reversed_word = ""
    for letter in word:
        reversed_word = letter + reversed_word
    if word == reversed_word:
        return True
    else:
        return False

word = input("Enter a word: ")
if is_palindrome(word):
    print(word, "is a palindrome")
else:
    print(word, "is not a palindrome")
