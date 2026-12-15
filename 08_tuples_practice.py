# ==========================================
# TUPLES - PRACTICE WITH SOLUTIONS
# ==========================================

# Q1. Create a tuple containing 10 integers.
numbers = (10, 20, 30, 40, 50, 60, 70, 80, 90, 100)

print("Tuple:", numbers)


# Q2. Print first, last and middle elements.
print("First element:", numbers[0])
print("Last element:", numbers[-1])
print("Middle element:", numbers[len(numbers) // 2])


# Q3. Reverse a tuple using slicing.
original = (1, 2, 3, 4, 5)

reversed_tuple = original[::-1]

print("Reversed tuple:", reversed_tuple)


# Q4. Count occurrences of a particular element.
values = (10, 20, 30, 20, 40, 20, 50)

print("Occurrences of 20:", values.count(20))


# Q5. Find the index of a given element.
numbers = (5, 10, 15, 20, 25)

print("Index of 15:", numbers.index(15))


# Q6. Convert a list into a tuple.
my_list = [10, 20, 30, 40, 50]

my_tuple = tuple(my_list)

print("Converted tuple:", my_tuple)


# Q7. Unpack a tuple into individual variables.
student = ("Manjiri", 22, "AI & DS")

name, age, branch = student

print("Name:", name)
print("Age:", age)
print("Branch:", branch)


# Q8. Find maximum, minimum and sum.
numbers = (45, 12, 89, 34, 67, 10)

print("Maximum:", max(numbers))
print("Minimum:", min(numbers))
print("Sum:", sum(numbers))


# Q9. Combine two tuples into one.
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)

combined_tuple = tuple1 + tuple2

print("Combined tuple:", combined_tuple)


# Q10. Check whether an element exists in a tuple.
fruits = ("apple", "banana", "mango", "orange")

if "mango" in fruits:
    print("Mango exists in the tuple")
else:
    print("Mango does not exist in the tuple")
