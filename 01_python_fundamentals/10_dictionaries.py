# ==========================================
# PYTHON DICTIONARIES
# ==========================================

# 1. Creating a Dictionary
student = {
    "name": "Manjiri",
    "age": 22,
    "branch": "AI & DS"
}

print(student)


# 2. Accessing Values
print(student["name"])
print(student.get("age"))


# 3. Adding New Key-Value Pairs
student["city"] = "Pune"

print(student)


# 4. Updating Values
student["age"] = 23

print(student)


# 5. Updating Multiple Values
student.update({"age": 22, "city": "Nagpur"})

print(student)


# 6. Removing Elements
student.pop("city")
print(student)

student.popitem()  # Removes the last inserted pair
print(student)


# 7. Keys, Values and Items
employee = {
    "name": "Rahul",
    "salary": 50000,
    "department": "IT"
}

print(employee.keys())
print(employee.values())
print(employee.items())


# 8. Iterating Through a Dictionary
for key, value in employee.items():
    print(key, ":", value)


# 9. Checking Whether a Key Exists
print("name" in employee)
print("age" not in employee)


# 10. Dictionary Length
print(len(employee))


# 11. Nested Dictionaries
students = {
    "student1": {
        "name": "Amit",
        "age": 21
    },
    "student2": {
        "name": "Priya",
        "age": 22
    }
}

print(students["student1"]["name"])


# 12. Dictionary from Two Lists
keys = ["name", "age", "city"]
values = ["Manjiri", 22, "Pune"]

result = dict(zip(keys, values))

print(result)


# 13. Dictionary Comprehension
squares = {x: x ** 2 for x in range(1, 6)}

print(squares)


# 14. setdefault()
details = {"name": "Manjiri"}

details.setdefault("age", 22)

print(details)


# 15. Copying a Dictionary
original = {"a": 1, "b": 2}
copied = original.copy()

print(copied)


# 16. Clear a Dictionary
copied.clear()

print(copied)
