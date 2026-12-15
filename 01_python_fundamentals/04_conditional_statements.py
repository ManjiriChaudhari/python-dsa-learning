
# ==========================================
# 04 - CONDITIONAL STATEMENTS IN PYTHON
# ==========================================

# 1. IF STATEMENT
# Executes code when a condition is True.

age = 20

if age >= 18:
    print("You are eligible to vote.")


# 2. IF-ELSE STATEMENT
# Executes one block if True, otherwise another block.

number = 7

if number % 2 == 0:
    print(number, "is even.")
else:
    print(number, "is odd.")


# 3. IF-ELIF-ELSE STATEMENT
# Checks multiple conditions.

marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Grade D")


# 4. CHECK POSITIVE, NEGATIVE OR ZERO

number = -5

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")


# 5. FIND THE LARGEST OF THREE NUMBERS

a = 15
b = 25
c = 10

if a >= b and a >= c:
    print("A is the largest")
elif b >= a and b >= c:
    print("B is the largest")
else:
    print("C is the largest")


# 6. NESTED IF STATEMENT
# An if statement inside another if statement.

age = 22
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("ID proof required")
else:
    print("Entry not allowed")


# 7. LOGICAL OPERATORS WITH CONDITIONS

age = 25
has_license = True

if age >= 18 and has_license:
    print("You can drive.")
else:
    print("You cannot drive.")


# 8. CHECK VOWEL OR CONSONANT

character = "a"

if character.lower() in "aeiou":
    print("Vowel")
else:
    print("Consonant")


# 9. SIMPLE CALCULATOR

num1 = 10
num2 = 5
operator = "+"

if operator == "+":
    print("Result:", num1 + num2)
elif operator == "-":
    print("Result:", num1 - num2)
elif operator == "*":
    print("Result:", num1 * num2)
elif operator == "/":
    if num2 != 0:
        print("Result:", num1 / num2)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator")


# 10. CHECK LEAP YEAR

year = 2024

if year % 400 == 0:
    print("Leap year")
elif year % 100 == 0:
    print("Not a leap year")
elif year % 4 == 0:
    print("Leap year")
else:
    print("Not a leap year")
