# ==========================================
# FILE HANDLING - PRACTICE WITH SOLUTIONS
# ==========================================

from pathlib import Path


# Q1. Create a file and write text into it.
with open("practice.txt", "w") as file:
    file.write("Python is amazing!")

print("File created successfully")


# Q2. Read the contents of a file.
with open("practice.txt", "r") as file:
    content = file.read()

print(content)


# Q3. Append new text to an existing file.
with open("practice.txt", "a") as file:
    file.write("\nLearning Python File Handling.")

print("Text appended")


# Q4. Read a file line by line.
with open("practice.txt", "r") as file:
    for line in file:
        print(line.strip())


# Q5. Count the number of lines in a file.
with open("practice.txt", "r") as file:
    lines = file.readlines()

print("Number of lines:", len(lines))


# Q6. Count the number of words in a file.
with open("practice.txt", "r") as file:
    content = file.read()

words = content.split()

print("Word count:", len(words))


# Q7. Count the number of characters in a file.
print("Character count:", len(content))


# Q8. Copy contents from one file to another.
with open("practice.txt", "r") as source:
    content = source.read()

with open("copy.txt", "w") as destination:
    destination.write(content)

print("File copied successfully")


# Q9. Check whether a file exists.
file_path = Path("practice.txt")

if file_path.exists():
    print("File exists")
else:
    print("File does not exist")


# Q10. Write multiple lines into a file.
lines = [
    "Python\n",
    "Data Science\n",
    "Machine Learning\n",
    "Deep Learning\n"
]

with open("subjects.txt", "w") as file:
    file.writelines(lines)

print("Multiple lines written")


# Q11. Find the longest word in a file.
with open("practice.txt", "r") as file:
    words = file.read().split()

if words:
    longest = max(words, key=len)
    print("Longest word:", longest)


# Q12. Search for a particular word in a file.
search_word = "Python"

with open("practice.txt", "r") as file:
    content = file.read()

if search_word in content:
    print("Word found")
else:
    print("Word not found")
