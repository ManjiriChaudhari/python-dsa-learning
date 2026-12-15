# ==========================================
# PYTHON TUPLES
# ==========================================

# 1. Creating Tuples
numbers = (10, 20, 30, 40, 50)
print("Tuple:", numbers)


# 2. Accessing Elements
print("First:", numbers[0])
print("Last:", numbers[-1])


# 3. Tuple Slicing
print("Slicing:", numbers[1:4])
print("Reversed:", numbers[::-1])


# 4. Tuple Methods
values = (10, 20, 30, 20, 40, 20)

print("Count:", values.count(20))
print("Index:", values.index(30))


# 5. Tuple Packing
student = ("Manjiri", 22, "AI & DS")


# 6. Tuple Unpacking
name, age, branch = student

print(name)
print(age)
print(branch)


# 7. Extended Unpacking
data = (10, 20, 30, 40, 50)

first, *middle, last = data

print(first)
print(middle)
print(last)


# 8. Tuple Concatenation
a = (1, 2, 3)
b = (4, 5, 6)

result = a + b
print(result)


# 9. Tuple Repetition
repeated = (1, 2) * 3

print(repeated)


# 10. Built-in Functions
numbers = (10, 20, 30, 40, 50)

print("Length:", len(numbers))
print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))


# 11. Membership Testing
print(20 in numbers)
print(100 not in numbers)


# 12. Nested Tuples
matrix = ((1, 2), (3, 4), (5, 6))

print(matrix[0])
print(matrix[1][0])
