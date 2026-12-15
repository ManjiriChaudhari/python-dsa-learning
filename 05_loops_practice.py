# ==========================================
# LOOPS - PRACTICE WITH SOLUTIONS
# ==========================================

# Q1. Print numbers from 1 to 10.
for i in range(1, 11):
    print(i)


# Q2. Print even numbers from 1 to 50.
for i in range(1, 51):
    if i % 2 == 0:
        print(i)


# Q3. Calculate the sum of first 10 natural numbers.
total = 0

for i in range(1, 11):
    total += i

print("Sum:", total)


# Q4. Print multiplication table.
number = 5

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


# Q5. Calculate factorial using a loop.
number = 5
factorial = 1

for i in range(1, number + 1):
    factorial *= i

print("Factorial:", factorial)


# Q6. Count the digits in a number.
number = 12345
count = 0

while number > 0:
    number //= 10
    count += 1

print("Digits:", count)


# Q7. Reverse a number.
number = 1234
reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number //= 10

print("Reverse:", reverse)


# Q8. Check whether a number is prime.
number = 17
is_prime = True

if number <= 1:
    is_prime = False
else:
    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            is_prime = False
            break

if is_prime:
    print("Prime number")
else:
    print("Not a prime number")


# Q9. Print Fibonacci series.
n = 10
a, b = 0, 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

print()


# Q10. Demonstrate break and continue.
for i in range(1, 11):

    if i == 5:
        continue

    if i == 9:
        break

    print(i)


# Q11. Print a star pattern.
for i in range(1, 6):
    print("*" * i)


# Q12. Calculate the sum of digits.
number = 12345
total = 0

while number > 0:
    digit = number % 10
    total += digit
    number //= 10

print("Sum of digits:", total)
