# ==========================================
# OOP - PRACTICE WITH SOLUTIONS
# ==========================================

# Q1. Create a Student class with name and age.
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


student = Student("Manjiri", 22)
student.display()


# Q2. Create a Rectangle class to calculate area.
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


rectangle = Rectangle(10, 5)

print("Area:", rectangle.area())


# Q3. Create a Circle class to calculate area.
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2


circle = Circle(7)

print("Circle area:", circle.area())


# Q4. Create an Employee class with salary.
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print(self.name, self.salary)


employee = Employee("Rahul", 50000)
employee.display()


# Q5. Demonstrate inheritance.
class Animal:
    def eat(self):
        print("Animal is eating")


class Dog(Animal):
    def bark(self):
        print("Dog is barking")


dog = Dog()

dog.eat()
dog.bark()


# Q6. Demonstrate method overriding.
class Animal:
    def sound(self):
        print("Animal sound")


class Cat(Animal):
    def sound(self):
        print("Meow")


cat = Cat()
cat.sound()


# Q7. Demonstrate encapsulation.
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Invalid withdrawal")

    def get_balance(self):
        return self.__balance


account = BankAccount(5000)

account.deposit(1000)
account.withdraw(2000)

print("Balance:", account.get_balance())


# Q8. Demonstrate polymorphism.
class Car:
    def start(self):
        print("Car started")


class Bike:
    def start(self):
        print("Bike started")


vehicles = [Car(), Bike()]

for vehicle in vehicles:
    vehicle.start()


# Q9. Create a class with a class variable.
class Student:
    college = "ABC College"

    def __init__(self, name):
        self.name = name


student1 = Student("Manjiri")
student2 = Student("Rahul")

print(student1.college)
print(student2.college)


# Q10. Demonstrate a static method.
class Calculator:

    @staticmethod
    def multiply(a, b):
        return a * b


print(Calculator.multiply(10, 5))


# Q11. Create a class to manage bank deposits and withdrawals.
class Bank:
    def __init__(self, balance=0):
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount

    def display_balance(self):
        print("Balance:", self.balance)


bank = Bank(10000)

bank.deposit(2000)
bank.withdraw(3000)

bank.display_balance()


# Q12. Demonstrate abstraction.
from abc import ABC, abstractmethod


class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass


class Car(Vehicle):
    def start(self):
        print("Car engine started")


car = Car()
car.start()


# Q13. Create a class to calculate student grades.
class StudentResult:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 75:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 40:
            return "D"
        else:
            return "Fail"


result = StudentResult("Manjiri", 85)

print("Grade:", result.grade())


# Q14. Demonstrate constructor inheritance.
class Person:
    def __init__(self, name):
        self.name = name


class Employee(Person):
    def __init__(self, name, salary):
        super().__init__(name)
        self.salary = salary


employee = Employee("Manjiri", 50000)

print(employee.name)
print(employee.salary)


# Q15. Create a simple Library class.
class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def display_books(self):
        for book in self.books:
            print(book)


library = Library()

library.add_book("Python Programming")
library.add_book("Machine Learning")
library.add_book("Deep Learning")

library.display_books()
