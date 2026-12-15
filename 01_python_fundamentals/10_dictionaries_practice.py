# ==========================================
# DICTIONARIES - PRACTICE WITH SOLUTIONS
# ==========================================

# Q1. Create a dictionary containing student details.
student = {
    "name": "Manjiri",
    "age": 22,
    "branch": "AI & DS",
    "college": "Ajeenkya DY Patil"
}

print(student)


# Q2. Access the name and age.
print("Name:", student["name"])
print("Age:", student["age"])


# Q3. Add a new key-value pair.
student["city"] = "Pune"

print(student)


# Q4. Update an existing value.
student["age"] = 23

print(student)


# Q5. Remove a key from the dictionary.
student.pop("city")

print(student)


# Q6. Print all keys and values.
for key, value in student.items():
    print(key, ":", value)


# Q7. Count the frequency of each character.
text = "programming"

frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

print(frequency)


# Q8. Find the student with the highest marks.
marks = {
    "Amit": 85,
    "Priya": 92,
    "Rahul": 78,
    "Neha": 95
}

topper = max(marks, key=marks.get)

print("Topper:", topper)
print("Marks:", marks[topper])


# Q9. Merge two dictionaries.
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}

merged = {**dict1, **dict2}

print(merged)


# Q10. Create a dictionary using two lists.
keys = ["name", "age", "city"]
values = ["Manjiri", 22, "Pune"]

result = dict(zip(keys, values))

print(result)


# Q11. Create a dictionary containing squares of numbers.
squares = {x: x ** 2 for x in range(1, 11)}

print(squares)


# Q12. Find the sum of all dictionary values.
numbers = {
    "a": 10,
    "b": 20,
    "c": 30
}

total = sum(numbers.values())

print("Sum:", total)


# Q13. Check whether a key exists.
details = {"name": "Manjiri", "age": 22}

if "name" in details:
    print("Key exists")
else:
    print("Key does not exist")


# Q14. Group words by their first letter.
words = ["apple", "ant", "banana", "ball", "cat"]

grouped = {}

for word in words:
    first_letter = word[0]

    grouped.setdefault(first_letter, []).append(word)

print(grouped)
