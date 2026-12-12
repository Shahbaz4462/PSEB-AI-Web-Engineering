# PSEB AI Web Engineering - Strings
# Strings assignment (15 tasks)
# Muhammad Shahbaz - IUB (SE 4M)

name = "Muhammad Shahbaz"
sentence = "Python is easy to learn"


# Task 1: Length of a string
print("Task 1: Length of name =", len(name))

# Task 2: Uppercase and lowercase
print("Task 2: Uppercase =", name.upper())
print("Task 2: Lowercase =", name.lower())

# Task 3: Reverse a string
print("Task 3: Reversed name =", name[::-1])

# Task 4: Count vowels in a string
vowels = "aeiouAEIOU"
vowel_count = 0
for letter in name:
    if letter in vowels:
        vowel_count = vowel_count + 1
print("Task 4: Vowels in name =", vowel_count)

# Task 5: Count a character in a string
print("Task 5: Letter 'a' appears", name.count("a"), "times")

# Task 6: Replace a word in a string
print("Task 6:", sentence.replace("easy", "fun"))

# Task 7: Split a sentence into words
words = sentence.split()
print("Task 7: Words =", words)

# Task 8: Join a list into a sentence
word_list = ["I", "love", "Python", "programming"]
print("Task 8:", " ".join(word_list))

# Task 9: Check palindrome
word = "madam"
if word == word[::-1]:
    print("Task 9:", word, "is a palindrome")
else:
    print("Task 9:", word, "is not a palindrome")

# Task 10: Remove spaces from a string
print("Task 10: Without spaces =", name.replace(" ", ""))

# Task 11: Title case
text = "ai web engineering course"
print("Task 11: Title case =", text.title())

# Task 12: Find index of a substring
print("Task 12: Index of 'easy' =", sentence.find("easy"))

# Task 13: First and last character
print("Task 13: First letter =", name[0], "| Last letter =", name[-1])

# Task 14: Count words in a sentence
print("Task 14: Total words =", len(sentence.split()))

# Task 15: Extract initials from full name
initials = ""
for part in name.split():
    initials = initials + part[0] + "."
print("Task 15: Initials =", initials)
