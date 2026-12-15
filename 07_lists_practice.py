# ==========================================
# LISTS - PRACTICE WITH SOLUTIONS
# ==========================================

# Q1. Create a list of 10 integers.
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

print(numbers)


# Q2. Print first, last and middle elements.
print("First:", numbers[0])
print("Last:", numbers[-1])
print("Middle:", numbers[len(numbers) // 2])


# Q3. Reverse a list without using reverse().
original = [1, 2, 3, 4, 5]

reversed_list = original[::-1]

print(reversed_list)


# Q4. Find largest and smallest elements.
values = [45, 12, 89, 34, 67, 10]

print("Largest:", max(values))
print("Smallest:", min(values))


# Q5. Calculate sum and average.
marks = [80, 75, 90, 85, 70]

total = sum(marks)
average = total / len(marks)

print("Sum:", total)
print("Average:", average)


# Q6. Remove duplicate elements.
duplicate_list = [1, 2, 2, 3, 4, 4, 5]

unique_list = list(dict.fromkeys(duplicate_list))

print(unique_list)


# Q7. Count even and odd numbers.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_count = 0
odd_count = 0

for number in numbers:
    if number % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Even:", even_count)
print("Odd:", odd_count)


# Q8. Sort a list in ascending and descending order.
numbers = [50, 20, 40, 10, 30]

ascending = sorted(numbers)
descending = sorted(numbers, reverse=True)

print("Ascending:", ascending)
print("Descending:", descending)


# Q9. Create a list containing squares.
numbers = [1, 2, 3, 4, 5]

squares = [number ** 2 for number in numbers]

print(squares)


# Q10. Extract numbers divisible by 5.
numbers = [10, 12, 15, 20, 23, 25, 30, 33]

result = [number for number in numbers if number % 5 == 0]

print(result)
