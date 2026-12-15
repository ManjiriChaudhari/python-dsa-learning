# ==========================================
# CONDITIONAL STATEMENTS - PRACTICE WITH SOLUTIONS
# ==========================================

# Q1. Check whether a number is positive, negative or zero.
number = -5

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


# Q2. Check whether a number is even or odd.
number = 15

if number % 2 == 0:
    print("Even")
else:
    print("Odd")


# Q3. Find the largest of two numbers.
a = 25
b = 40

if a > b:
    print(a)
else:
    print(b)


# Q4. Find the largest of three numbers.
a = 10
b = 50
c = 30

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# Q5. Check voting eligibility.
age = 20

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")


# Q6. Calculate grade based on marks.
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
elif marks >= 40:
    print("Grade D")
else:
    print("Fail")


# Q7. Check whether a year is a leap year.
year = 2024

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")


# Q8. Check whether a number is divisible by 5 and 11.
number = 55

if number % 5 == 0 and number % 11 == 0:
    print("Divisible by both")
else:
    print("Not divisible by both")


# Q9. Simple login validation.
username = "admin"
password = "python123"

if username == "admin" and password == "python123":
    print("Login successful")
else:
    print("Invalid credentials")


# Q10. Build a simple calculator.
a = 20
b = 10
operator = "+"

if operator == "+":
    print(a + b)
elif operator == "-":
    print(a - b)
elif operator == "*":
    print(a * b)
elif operator == "/":
    if b != 0:
        print(a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid operator")
