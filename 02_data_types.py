"""
02 - DATA TYPES IN PYTHON
=========================

A data type describes the kind of value stored in a variable.

Common built-in types:
    str   - text
    int   - whole numbers
    float - decimal numbers
    bool  - True or False
    NoneType - absence of a value

Run:
    python 02_data_types.py
"""

# 1. Integer (int)
age = 22
year = 2026
print("Integer:", age, "| Type:", type(age))


# 2. Float (float)
price = 149.50
temperature = 28.6
print("\\nFloat:", price, "| Type:", type(price))


# 3. String (str)
language = "Python"
message = 'Learning is a process.'
print("\\nString:", language, "| Type:", type(language))


# 4. Boolean (bool)
is_active = True
has_completed_task = False
print("\\nBoolean:", is_active, "| Type:", type(is_active))


# 5. None
middle_name = None
print("\\nNone value:", middle_name, "| Type:", type(middle_name))


# 6. Type conversion (also called type casting)
number_as_text = "100"
number_as_integer = int(number_as_text)

decimal_number = 12.8
whole_number = int(decimal_number)  # int() removes the decimal part.

marks = 85
marks_as_text = str(marks)

print("\\nConverted string to integer:", number_as_integer)
print("Converted float to integer:", whole_number)
print("Converted integer to string:", marks_as_text)


# 7. Taking input
# input() always returns a string.
# Uncomment these lines to try them:
#
# user_name = input("Enter your name: ")
# user_age = int(input("Enter your age: "))
# print(f"Hello {user_name}. Next year you will be {user_age + 1}.")


# 8. Checking types and conversions safely
value = "45"
if value.isdigit():
    value = int(value)
    print("\\nConverted value:", value)
else:
    print("\\nThe value is not a whole-number string.")


# PRACTICE
# 1. Create one variable for each: int, float, str, bool, and None.
# 2. Convert "250" into an integer and add 50.
# 3. Ask the user for two numbers and print their sum.
#    Hint: convert input() values using float() or int().
