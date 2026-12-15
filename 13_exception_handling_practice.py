# ==========================================
# EXCEPTION HANDLING - PRACTICE WITH SOLUTIONS
# ==========================================

# Q1. Handle division by zero.
try:
    a = 10
    b = 0

    result = a / b
    print(result)

except ZeroDivisionError:
    print("Division by zero is not allowed")


# Q2. Handle invalid integer conversion.
try:
    number = int("Python")
    print(number)

except ValueError:
    print("Invalid integer")


# Q3. Handle list index error.
numbers = [10, 20, 30]

try:
    print(numbers[5])

except IndexError:
    print("List index out of range")


# Q4. Handle missing dictionary key.
student = {"name": "Manjiri", "age": 22}

try:
    print(student["city"])

except KeyError:
    print("Key not found")


# Q5. Use try, except, else and finally.
try:
    number = int("100")

except ValueError:
    print("Invalid input")

else:
    print("Number:", number)

finally:
    print("Program completed")


# Q6. Handle multiple exceptions.
try:
    a = int("10")
    b = 0

    print(a / b)

except ValueError:
    print("Invalid conversion")

except ZeroDivisionError:
    print("Cannot divide by zero")


# Q7. Raise an exception for negative numbers.
number = -10

try:
    if number < 0:
        raise ValueError("Negative numbers are not allowed")

except ValueError as error:
    print(error)


# Q8. Create a custom exception for invalid marks.
class InvalidMarksError(Exception):
    pass


try:
    marks = 120

    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks must be between 0 and 100")

    print("Valid marks")

except InvalidMarksError as error:
    print(error)


# Q9. Create a function that safely divides two numbers.
def safe_divide(a, b):
    try:
        return a / b

    except ZeroDivisionError:
        return "Cannot divide by zero"


print(safe_divide(10, 2))
print(safe_divide(10, 0))


# Q10. Validate age using exception handling.
def validate_age(age):
    try:
        age = int(age)

        if age < 0:
            raise ValueError("Age cannot be negative")

        return "Valid age"

    except ValueError as error:
        return str(error)


print(validate_age("22"))
print(validate_age("-5"))
print(validate_age("abc"))
