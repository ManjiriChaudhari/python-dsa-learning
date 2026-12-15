# ==========================================
# FUNCTIONS - PRACTICE WITH SOLUTIONS
# ==========================================

# Q1. Create a function that prints Hello Python.
def greet():
    print("Hello Python")

greet()


# Q2. Function accepting a name.
def greet_person(name):
    print("Hello", name)

greet_person("Manjiri")


# Q3. Function that returns the sum of two numbers.
def add(a, b):
    return a + b

print(add(10, 20))


# Q4. Function that returns the square of a number.
def square(number):
    return number ** 2

print(square(5))


# Q5. Check whether a number is even or odd.
def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    return "Odd"

print(check_even_odd(15))


# Q6. Find the largest of three numbers.
def largest(a, b, c):
    return max(a, b, c)

print(largest(10, 50, 30))


# Q7. Calculate factorial using a function.
def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result *= i

    return result

print(factorial(5))


# Q8. Check whether a number is prime.
def is_prime(number):
    if number <= 1:
        return False

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            return False

    return True

print(is_prime(17))


# Q9. Demonstrate default arguments.
def welcome(name="Guest"):
    print("Welcome", name)

welcome()
welcome("Manjiri")


# Q10. Demonstrate *args.
def calculate_sum(*numbers):
    return sum(numbers)

print(calculate_sum(10, 20, 30, 40))


# Q11. Demonstrate **kwargs.
def employee_details(**details):
    for key, value in details.items():
        print(key, ":", value)

employee_details(name="Manjiri", age=22, department="AI")


# Q12. Demonstrate lambda function.
cube = lambda x: x ** 3

print(cube(4))


# Q13. Recursive function to calculate factorial.
def recursive_factorial(n):
    if n <= 1:
        return 1

    return n * recursive_factorial(n - 1)

print(recursive_factorial(5))


# Q14. Recursive sum of first n natural numbers.
def natural_sum(n):
    if n <= 0:
        return 0

    return n + natural_sum(n - 1)

print(natural_sum(10))
