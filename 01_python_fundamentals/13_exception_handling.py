# ==========================================
# PYTHON EXCEPTION HANDLING
# ==========================================

# 1. Basic Try-Except
try:
    number = int("abc")
except ValueError:
    print("Invalid conversion")


# 2. Handling Division by Zero
try:
    a = 10
    b = 0

    print(a / b)

except ZeroDivisionError:
    print("Cannot divide by zero")


# 3. Multiple Exceptions
try:
    numbers = [10, 20, 30]

    print(numbers[5])

except IndexError:
    print("Index does not exist")

except TypeError:
    print("Invalid data type")


# 4. Else Block
try:
    number = int("100")

except ValueError:
    print("Invalid number")

else:
    print("Conversion successful:", number)


# 5. Finally Block
try:
    print("Executing program")

except Exception:
    print("An error occurred")

finally:
    print("This block always executes")


# 6. Catching Multiple Exception Types
try:
    number = int("abc")

except (ValueError, TypeError):
    print("Invalid input")


# 7. Generic Exception Handling
try:
    result = 10 / 0

except Exception as error:
    print("Error:", error)


# 8. Raising an Exception
age = 15

try:
    if age < 18:
        raise ValueError("Age must be at least 18")

except ValueError as error:
    print(error)


# 9. Custom Exception
class InvalidAgeError(Exception):
    pass


try:
    age = 15

    if age < 18:
        raise InvalidAgeError("Not eligible")

except InvalidAgeError as error:
    print(error)


# 10. Input Validation
def divide(a, b):
    if b == 0:
        raise ValueError("Denominator cannot be zero")

    return a / b


try:
    print(divide(10, 2))

except ValueError as error:
    print(error)
