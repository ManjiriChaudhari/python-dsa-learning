# ==========================================
# PYTHON COMPREHENSIONS
# ==========================================

# 1. List Comprehension
squares = [x ** 2 for x in range(1, 6)]

print(squares)


# 2. List Comprehension with Condition
even_numbers = [x for x in range(1, 21) if x % 2 == 0]

print(even_numbers)


# 3. List Comprehension with If-Else
result = ["Even" if x % 2 == 0 else "Odd" for x in range(1, 6)]

print(result)


# 4. Extract Positive Numbers
numbers = [-5, 10, -2, 8, 0, 15]

positive = [x for x in numbers if x > 0]

print(positive)


# 5. Nested List Comprehension
matrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]

print(matrix)


# 6. Flatten a Nested List
nested = [[1, 2], [3, 4], [5, 6]]

flattened = [item for row in nested for item in row]

print(flattened)


# 7. Set Comprehension
squares = {x ** 2 for x in range(1, 6)}

print(squares)


# 8. Dictionary Comprehension
squares = {x: x ** 2 for x in range(1, 6)}

print(squares)


# 9. Dictionary Comprehension with Condition
even_squares = {
    x: x ** 2
    for x in range(1, 11)
    if x % 2 == 0
}

print(even_squares)


# 10. String Comprehension
text = "Python Programming"

vowels = [char for char in text.lower() if char in "aeiou"]

print(vowels)


# 11. Convert Temperatures
celsius = [0, 10, 20, 30, 40]

fahrenheit = [(temp * 9/5) + 32 for temp in celsius]

print(fahrenheit)


# 12. Generator Expression
squares = (x ** 2 for x in range(1, 6))

for square in squares:
    print(square)
