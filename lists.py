# ==========================================
# PYTHON LISTS
# ==========================================

# 1. Creating a List
fruits = ["apple", "banana", "mango", "orange"]
print("Fruits:", fruits)


# 2. Accessing List Elements
print("First element:", fruits[0])
print("Last element:", fruits[-1])


# 3. Modifying List Elements
fruits[1] = "grapes"
print("Modified list:", fruits)


# 4. List Slicing
numbers = [10, 20, 30, 40, 50, 60]

print("First three:", numbers[:3])
print("Last three:", numbers[-3:])
print("Reversed:", numbers[::-1])


# 5. Adding Elements
numbers.append(70)
numbers.insert(1, 15)
numbers.extend([80, 90])

print("After adding:", numbers)


# 6. Removing Elements
numbers.remove(30)
numbers.pop()
print("After removing:", numbers)


# 7. Sorting a List
values = [50, 10, 40, 20, 30]

values.sort()
print("Ascending:", values)

values.sort(reverse=True)
print("Descending:", values)


# 8. Finding Maximum and Minimum
print("Maximum:", max(values))
print("Minimum:", min(values))


# 9. List Length, Sum and Average
marks = [80, 75, 90, 85, 70]

print("Length:", len(marks))
print("Sum:", sum(marks))
print("Average:", sum(marks) / len(marks))


# 10. Counting and Finding Elements
numbers = [10, 20, 10, 30, 10, 40]

print("Count of 10:", numbers.count(10))
print("Index of 30:", numbers.index(30))


# 11. Iterating Through a List
for number in numbers:
    print(number)


# 12. List Comprehension
squares = [x ** 2 for x in range(1, 6)]
print("Squares:", squares)


# 13. List Comprehension with Condition
even_numbers = [x for x in range(1, 11) if x % 2 == 0]
print("Even numbers:", even_numbers)


# 14. Removing Duplicates
duplicate_list = [1, 2, 2, 3, 4, 4, 5]

unique_list = list(set(duplicate_list))
print("Unique elements:", unique_list)
