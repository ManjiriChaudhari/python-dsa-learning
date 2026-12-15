# ==========================================
# PYTHON SETS
# ==========================================

# 1. Creating Sets
numbers = {10, 20, 30, 40, 50}
print("Set:", numbers)


# 2. Sets Remove Duplicates
values = {10, 20, 20, 30, 30, 40}
print("Unique values:", values)


# 3. Creating an Empty Set
empty_set = set()
print(type(empty_set))


# 4. Adding Elements
numbers.add(60)
print("After add:", numbers)


# 5. Adding Multiple Elements
numbers.update([70, 80, 90])
print("After update:", numbers)


# 6. Removing Elements
numbers.remove(20)
print("After remove:", numbers)

numbers.discard(100)  # No error if element is absent
print("After discard:", numbers)


# 7. Pop an Element
removed = numbers.pop()
print("Removed:", removed)
print("Remaining:", numbers)


# 8. Set Union
a = {1, 2, 3}
b = {3, 4, 5}

print("Union:", a | b)
print("Union using method:", a.union(b))


# 9. Set Intersection
print("Intersection:", a & b)
print("Intersection using method:", a.intersection(b))


# 10. Set Difference
print("Difference:", a - b)
print("Difference using method:", a.difference(b))


# 11. Symmetric Difference
print("Symmetric Difference:", a ^ b)


# 12. Subset and Superset
x = {1, 2}
y = {1, 2, 3, 4}

print("Subset:", x.issubset(y))
print("Superset:", y.issuperset(x))


# 13. Disjoint Sets
p = {1, 2}
q = {3, 4}

print("Disjoint:", p.isdisjoint(q))


# 14. Iterating Through Sets
for item in a:
    print(item)


# 15. Frozen Set
fixed = frozenset([1, 2, 3, 4])
print("Frozen set:", fixed)

# fixed.add(5)  # This would raise an AttributeError


# 16. Set Length
print("Length:", len(a))


# 17. Membership Testing
print(2 in a)
print(10 not in a)
