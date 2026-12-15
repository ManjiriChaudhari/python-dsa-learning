
# ==========================================
# 05 - LOOPS IN PYTHON
# ==========================================


# 1. FOR LOOP
# A for loop is used to repeat a block of code.

print("Numbers from 1 to 5:")

for i in range(1, 6):
    print(i)


# 2. WHILE LOOP
# A while loop runs as long as a condition is True.

print("\nWhile loop:")

i = 1

while i <= 5:
    print(i)
    i += 1


# 3. RANGE FUNCTION
# range(start, stop, step)

print("\nRange examples:")

for i in range(1, 10, 2):
    print(i)


# 4. PRINT MULTIPLICATION TABLE

number = 5

print("\nMultiplication table of", number)

for i in range(1, 11):
    print(number, "x", i, "=", number * i)


# 5. BREAK STATEMENT
# break stops the loop immediately.

print("\nBreak example:")

for i in range(1, 10):
    if i == 5:
        break
    print(i)


# 6. CONTINUE STATEMENT
# continue skips the current iteration.

print("\nContinue example:")

for i in range(1, 6):
    if i == 3:
        continue
    print(i)


# 7. PASS STATEMENT
# pass is a placeholder. It does nothing.

print("\nPass example:")

for i in range(1, 4):
    pass

print("Loop completed")


# 8. NESTED LOOPS
# A loop inside another loop.

print("\nNested loop:")

for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)


# 9. LOOP WITH ELSE
# The else block runs when the loop finishes normally.

print("\nLoop else example:")

for i in range(1, 4):
    print(i)
else:
    print("Loop completed successfully")


# 10. FACTORIAL OF A NUMBER

number = 5
factorial = 1

for i in range(1, number + 1):
    factorial *= i

print("\nFactorial of", number, "is", factorial)


# 11. REVERSE A NUMBER

number = 1234
reverse = 0

while number > 0:
    digit = number % 10
    reverse = reverse * 10 + digit
    number //= 10

print("\nReversed number:", reverse)


# 12. COUNT DIGITS IN A NUMBER

number = 12345
count = 0

while number > 0:
    count += 1
    number //= 10

print("\nNumber of digits:", count)
