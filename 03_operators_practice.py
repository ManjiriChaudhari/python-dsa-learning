# ==========================================
# OPERATORS - PRACTICE WITH SOLUTIONS
# ==========================================

# Q1. Perform arithmetic operations.
a = 20
b = 10

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Floor Division:", a // b)
print("Modulus:", a % b)
print("Exponent:", a ** b)


# Q2. Check whether two numbers are equal.
a = 10
b = 20

print(a == b)


# Q3. Find the greater number.
a = 50
b = 30

print(a > b)


# Q4. Demonstrate logical operators.
age = 22
has_id = True

print(age >= 18 and has_id)
print(age >= 18 or has_id)
print(not has_id)


# Q5. Check whether a number is between 10 and 50.
number = 25

print(number >= 10 and number <= 50)


# Q6. Demonstrate assignment operators.
number = 10

number += 5
print(number)

number -= 3
print(number)

number *= 2
print(number)

number //= 4
print(number)


# Q7. Check whether a number is even.
number = 24

print(number % 2 == 0)


# Q8. Demonstrate membership operators.
fruits = ["apple", "banana", "mango"]

print("apple" in fruits)
print("grapes" not in fruits)


# Q9. Demonstrate identity operators.
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)
print(a is c)
print(a == c)


# Q10. Calculate the result of an expression.
result = (10 + 5) * 2 - 8 / 4

print(result)
