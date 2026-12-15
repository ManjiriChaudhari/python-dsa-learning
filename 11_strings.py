# ==========================================
# PYTHON STRINGS
# ==========================================

# 1. Creating Strings
name = "Python"
message = 'Learning Python'

print(name)
print(message)


# 2. String Indexing
language = "Python"

print(language[0])
print(language[2])
print(language[-1])


# 3. String Slicing
text = "Programming"

print(text[0:6])
print(text[:5])
print(text[5:])
print(text[::-1])


# 4. String Length
print(len(text))


# 5. Changing Case
message = "hello python"

print(message.upper())
print(message.lower())
print(message.capitalize())
print(message.title())
print(message.swapcase())


# 6. Removing Spaces
text = "  Python Programming  "

print(text.strip())
print(text.lstrip())
print(text.rstrip())


# 7. Searching in Strings
text = "Python Programming"

print(text.find("Programming"))
print(text.index("Python"))
print(text.count("m"))


# 8. Replacing Text
text = "I like Java"

print(text.replace("Java", "Python"))


# 9. Checking String Contents
text = "Python123"

print(text.isalnum())
print(text.isalpha())
print(text.isdigit())
print(text.islower())
print(text.isupper())
print(text.isspace())


# 10. Splitting Strings
text = "Python,Java,C++"

languages = text.split(",")

print(languages)


# 11. Joining Strings
words = ["Python", "is", "powerful"]

sentence = " ".join(words)

print(sentence)


# 12. String Concatenation
first = "Hello"
second = "Python"

print(first + " " + second)


# 13. String Repetition
print("Python " * 3)


# 14. String Formatting
name = "Manjiri"
age = 22

print("My name is {} and I am {} years old".format(name, age))


# 15. f-Strings
print(f"My name is {name} and I am {age} years old")


# 16. Escape Characters
print("Hello\nPython")
print("Hello\tPython")
print("He said \"Hello\"")


# 17. Checking Prefix and Suffix
text = "python.py"

print(text.startswith("python"))
print(text.endswith(".py"))


# 18. Character Iteration
for char in "Python":
    print(char)


# 19. String Immutability
text = "Python"

# text[0] = "J"  # TypeError

text = "J" + text[1:]

print(text)


# 20. Enumerate
for index, char in enumerate("Python"):
    print(index, char)
