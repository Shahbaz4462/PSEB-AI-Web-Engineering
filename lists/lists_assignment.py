# PSEB AI Web Engineering - Lists
# Lists assignment (15 tasks)
# Muhammad Shahbaz - IUB (SE 4M)

numbers = [45, 12, 78, 12, 33, 90, 56]


# Task 1: Create and print a list
print("Task 1: List =", numbers)

# Task 2: Append an item
numbers.append(100)
print("Task 2: After append =", numbers)

# Task 3: Insert an item at a position
numbers.insert(1, 25)
print("Task 3: After insert =", numbers)

# Task 4: Remove an item by value
numbers.remove(33)
print("Task 4: After remove 33 =", numbers)

# Task 5: Pop the last item
last_item = numbers.pop()
print("Task 5: Popped item =", last_item)
print("Task 5: List now =", numbers)

# Task 6: Sort ascending and descending
print("Task 6: Ascending =", sorted(numbers))
print("Task 6: Descending =", sorted(numbers, reverse=True))

# Task 7: Reverse the list
print("Task 7: Reversed =", numbers[::-1])

# Task 8: Sum of all items
print("Task 8: Sum =", sum(numbers))

# Task 9: Maximum and minimum
print("Task 9: Max =", max(numbers), "| Min =", min(numbers))

# Task 10: Count occurrence of an item
print("Task 10: 12 appears", numbers.count(12), "times")

# Task 11: Index of an element
print("Task 11: Index of 78 =", numbers.index(78))

# Task 12: Slice first 3 items
print("Task 12: First 3 items =", numbers[:3])

# Task 13: List comprehension - squares
squares = [n * n for n in numbers]
print("Task 13: Squares =", squares)

# Task 14: Filter even numbers
even_numbers = [n for n in numbers if n % 2 == 0]
print("Task 14: Even numbers =", even_numbers)

# Task 15: Merge two lists and remove duplicates
more_numbers = [12, 200, 45, 300]
merged = numbers + more_numbers
unique = list(set(merged))
print("Task 15: Merged =", merged)
print("Task 15: Without duplicates =", sorted(unique))
