# PSEB AI Web Engineering - Functions
# Q7: Count vowels in a string
# Muhammad Shahbaz - IUB (SE 4M)

def count_vowels(text):
    count = 0
    for letter in text:
        if letter in "aeiouAEIOU":
            count = count + 1
    return count

word = input("Enter a word or sentence: ")
print("Number of vowels:", count_vowels(word))
