"""
03 - OPERATORS IN PYTHON
========================

Operators perform operations on values.

Main categories:
    Arithmetic, comparison, assignment, logical,
    membership, and identity operators.

Run:
    python 03_operators.py
"""

# 1. Arithmetic operators
a = 10
b = 3

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)          # Always gives a float.
print("Floor division:", a // b)   # Quotient without fractional part.
print("Modulus:", a % b)           # Remainder.
print("Exponent:", a ** b)         # Power: 10 raised to 3.


# 2. Comparison operators
# These expressions return True or False.
print("\\nEqual:", a == b)
print("Not equal:", a != b)
print("Greater than:", a > b)
print("Less than:", a < b)
print("Greater than or equal:", a >= b)
print("Less than or equal:", a <= b)


# 3. Assignment operators
count = 5
count += 2  # Same as count = count + 2
print("\\nAfter += 2:", count)

count -= 1
print("After -= 1:", count)

count *= 2
print("After *= 2:", count)

count //= 3
print("After //= 3:", count)


# 4. Logical operators
age = 22
has_id = True

print("\\nEligible:", age >= 18 and has_id)
print("Discount available:", age < 18 or has_id)
print("Not eligible:", not (age >= 18))


# 5. Membership operators
skills = ["Python", "SQL", "Machine Learning"]

print("\\nPython in skills:", "Python" in skills)
print("Java not in skills:", "Java" not in skills)


# 6. Identity operators
first_list = [1, 2, 3]
second_list = [1, 2, 3]
third_list = first_list

# == compares values; is checks whether both names refer to the same object.
print("\\nfirst_list == second_list:", first_list == second_list)
print("first_list is second_list:", first_list is second_list)
print("first_list is third_list:", first_list is third_list)


# 7. Operator precedence
result = 2 + 3 * 4
print("\\nWithout parentheses:", result)

result = (2 + 3) * 4
print("With parentheses:", result)


# PRACTICE
# 1. Take two numbers and display their sum, difference, product and remainder.
# 2. Check whether a number is even using the modulus operator.
# 3. Check whether a person is eligible to vote (age >= 18).
# 4. Check whether "Python" exists in a list of programming languages.
