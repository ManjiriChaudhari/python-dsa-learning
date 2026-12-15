
# ==========================================
# 06 - FUNCTIONS IN PYTHON
# ==========================================


# 1. BASIC FUNCTION

def greet():
    print("Hello! Welcome to Python.")


greet()


# 2. FUNCTION WITH PARAMETERS

def greet_user(name):
    print("Hello", name)


greet_user("Manjiri")
greet_user("Rahul")


# 3. FUNCTION WITH MULTIPLE PARAMETERS

def add(a, b):
    print("Sum:", a + b)


add(10, 20)


# 4. FUNCTION WITH RETURN STATEMENT

def multiply(a, b):
    return a * b


result = multiply(5, 4)
print("Multiplication:", result)


# 5. DEFAULT ARGUMENTS

def welcome(name="Guest"):
    print("Welcome", name)


welcome()
welcome("Manjiri")


# 6. KEYWORD ARGUMENTS

def student(name, age):
    print("Name:", name)
    print("Age:", age)


student(age=22, name="Manjiri")


# 7. *ARGS
# Accepts multiple positional arguments.

def add_numbers(*args):
    total = 0

    for number in args:
        total += number

    print("Total:", total)


add_numbers(10, 20, 30)
add_numbers(5, 10, 15, 20)


# 8. **KWARGS
# Accepts multiple keyword arguments.

def student_details(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)


student_details(
    name="Manjiri",
    age=22,
    branch="AI & Data Science"
)


# 9. LAMBDA FUNCTION

square = lambda number: number * number

print("Square:", square(5))


# 10. LAMBDA WITH MULTIPLE ARGUMENTS

add_lambda = lambda a, b: a + b

print("Addition:", add_lambda(10, 20))


# 11. LOCAL VARIABLE

def local_example():
    message = "I am a local variable"
    print(message)


local_example()


# 12. GLOBAL VARIABLE

name = "Manjiri"

def global_example():
    print("Hello", name)


global_example()


# 13. GLOBAL KEYWORD

count = 10

def update_count():
    global count
    count = 20


update_count()

print("Updated count:", count)


# 14. CHECK EVEN OR ODD USING FUNCTION

def check_even_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"


print(check_even_odd(10))
print(check_even_odd(7))


# 15. FACTORIAL USING FUNCTION

def factorial(number):
    result = 1

    for i in range(1, number + 1):
        result *= i

    return result


print("Factorial:", factorial(5))


# 16. PRIME NUMBER CHECK USING FUNCTION

def is_prime(number):

    if number <= 1:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True


print("Is prime?", is_prime(7))
print("Is prime?", is_prime(10))
