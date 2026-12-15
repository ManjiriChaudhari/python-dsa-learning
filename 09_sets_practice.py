# ==========================================
# SETS - PRACTICE WITH SOLUTIONS
# ==========================================

# Q1. Create a set containing 10 integers.
numbers = {10, 20, 30, 40, 50, 60, 70, 80, 90, 100}
print(numbers)


# Q2. Remove duplicate elements from a list.
values = [1, 2, 2, 3, 4, 4, 5, 5]
unique_values = set(values)

print("Unique values:", unique_values)


# Q3. Add and remove elements from a set.
numbers = {10, 20, 30}

numbers.add(40)
numbers.remove(20)

print(numbers)


# Q4. Find the union of two sets.
a = {1, 2, 3}
b = {3, 4, 5}

print(a.union(b))


# Q5. Find the intersection of two sets.
print(a.intersection(b))


# Q6. Find the difference between two sets.
print(a.difference(b))


# Q7. Find the symmetric difference.
print(a.symmetric_difference(b))


# Q8. Check whether one set is a subset of another.
x = {1, 2}
y = {1, 2, 3, 4}

print(x.issubset(y))


# Q9. Find common elements in two lists.
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

common = set(list1) & set(list2)

print("Common elements:", common)


# Q10. Find elements present in only one list.
list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]

unique = set(list1) ^ set(list2)

print("Unique elements:", unique)


# Q11. Check whether two sets are disjoint.
a = {1, 2, 3}
b = {4, 5, 6}

print(a.isdisjoint(b))


# Q12. Convert a set into a sorted list.
numbers = {50, 10, 40, 20, 30}

sorted_numbers = sorted(numbers)

print(sorted_numbers)
