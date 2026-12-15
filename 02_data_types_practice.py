# ==========================================
# DATA TYPES - PRACTICE WITH SOLUTIONS
# ==========================================

# Q1. Create variables of different data types.
name = "Manjiri"
age = 22
height = 5.5
is_student = False

print(type(name))
print(type(age))
print(type(height))
print(type(is_student))


# Q2. Convert an integer into a float.
number = 25
result = float(number)

print(result)
print(type(result))


# Q3. Convert a float into an integer.
price = 99.99
result = int(price)

print(result)


# Q4. Convert an integer into a string.
number = 100
result = str(number)

print(result)
print(type(result))


# Q5. Demonstrate string indexing.
language = "Python"

print(language[0])
print(language[-1])


# Q6. Demonstrate string slicing.
language = "Programming"

print(language[0:6])
print(language[::-1])


# Q7. Find the length of a string.
text = "Artificial Intelligence"

print(len(text))


# Q8. Convert a string into uppercase and lowercase.
text = "Python Programming"

print(text.upper())
print(text.lower())


# Q9. Demonstrate list, tuple, set and dictionary.
my_list = [10, 20, 30]
my_tuple = (10, 20, 30)
my_set = {10, 20, 30}
my_dict = {"name": "Manjiri", "age": 22}

print(my_list)
print(my_tuple)
print(my_set)
print(my_dict)


# Q10. Check the data type after conversion.
value = "123"
converted_value = int(value)

print(converted_value)
print(type(converted_value))
