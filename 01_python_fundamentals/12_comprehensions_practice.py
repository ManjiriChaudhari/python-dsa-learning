# ==========================================
# COMPREHENSIONS - PRACTICE WITH SOLUTIONS
# ==========================================

# Q1. Generate squares from 1 to 10.
squares = [x ** 2 for x in range(1, 11)]

print(squares)


# Q2. Generate even numbers from 1 to 50.
even_numbers = [x for x in range(1, 51) if x % 2 == 0]

print(even_numbers)


# Q3. Generate odd numbers from 1 to 50.
odd_numbers = [x for x in range(1, 51) if x % 2 != 0]

print(odd_numbers)


# Q4. Extract numbers greater than 10.
numbers = [5, 12, 8, 20, 15, 3, 25]

result = [x for x in numbers if x > 10]

print(result)


# Q5. Replace even numbers with Even and odd numbers with Odd.
result = ["Even" if x % 2 == 0 else "Odd" for x in range(1, 11)]

print(result)


# Q6. Convert all strings to uppercase.
words = ["python", "java", "c++"]

result = [word.upper() for word in words]

print(result)


# Q7. Extract vowels from a string.
text = "artificial intelligence"

vowels = [char for char in text if char in "aeiou"]

print(vowels)


# Q8. Remove duplicates using set comprehension.
numbers = [1, 2, 2, 3, 3, 4, 5]

unique = {x for x in numbers}

print(unique)


# Q9. Create a dictionary of numbers and their cubes.
cubes = {x: x ** 3 for x in range(1, 6)}

print(cubes)


# Q10. Flatten a nested list.
nested = [[1, 2], [3, 4], [5, 6]]

flattened = [x for row in nested for x in row]

print(flattened)


# Q11. Find common elements between two lists.
a = [1, 2, 3, 4, 5]
b = [3, 4, 5, 6, 7]

common = [x for x in a if x in b]

print(common)


# Q12. Generate multiplication pairs.
pairs = [(x, y) for x in range(1, 4) for y in range(1, 4)]

print(pairs)


# Q13. Filter words having more than 4 characters.
words = ["cat", "apple", "banana", "dog", "orange"]

result = [word for word in words if len(word) > 4]

print(result)


# Q14. Create a dictionary of word lengths.
words = ["Python", "Java", "Machine", "Learning"]

result = {word: len(word) for word in words}

print(result)
