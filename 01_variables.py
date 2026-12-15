"""
01 - VARIABLES IN PYTHON
========================

A variable is a name that refers to a value.

Python creates a variable when you assign a value using =.
You do not need to declare its type separately.

Run:
    python 01_variables.py
"""

# 1. Creating variables
name = "Manjiri"
age = 22
height = 1.65
is_learning_python = True

print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Learning Python:", is_learning_python)


# 2. Updating a variable
score = 10
print("\\nOriginal score:", score)

score = 15
print("Updated score:", score)


# 3. Assigning multiple variables
first_name, last_name = "Manjiri", "Chaudhari"
print("\\nFull name:", first_name, last_name)

# Assigning the same value to multiple variables
x = y = z = 0
print("Starting values:", x, y, z)


# 4. Naming rules
# Valid: user_name, age2, total_marks
# Invalid: 2age, user-name, class
# Python variable names are case-sensitive.
marks = 90
Marks = 95
print("\\nmarks:", marks)
print("Marks:", Marks)


# 5. Checking a variable's type
city = "Pune"
print("\\nType of city:", type(city))
print("Type of age:", type(age))


# 6. A small practical example
student_name = "Aarav"
maths_marks = 85
science_marks = 92
english_marks = 88

total_marks = maths_marks + science_marks + english_marks
average_marks = total_marks / 3

print("\\n--- Student Report ---")
print("Student:", student_name)
print("Total:", total_marks)
print("Average:", average_marks)


# PRACTICE
# 1. Create variables for your name, city, and favourite programming language.
# 2. Store marks in three subjects and calculate the total.
# 3. Create a variable, print it, update it, and print it again.
