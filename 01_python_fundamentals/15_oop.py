# ==========================================
# PYTHON OBJECT-ORIENTED PROGRAMMING
# ==========================================

# 1. Creating a Class and Object
class Student:
    def display(self):
        print("Hello, I am a student")
 

student1 = Student()
student1.display()


# 2. Constructor (__init__)
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


student1 = Student("Manjiri", 22)
student1.display()


# 3. Instance Variables
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary


employee1 = Employee("Rahul", 50000)

print(employee1.name)
print(employee1.salary)


# 4. Class Variables
class Car:
    wheels = 4

    def __init__(self, brand):
        self.brand = brand


car1 = Car("Toyota")
car2 = Car("Honda")

print(car1.wheels)
print(car2.wheels)


# 5. Instance Methods
class Calculator:
    def add(self, a, b):
        return a + b


calc = Calculator()

print(calc.add(10, 20))


# 6. Class Methods
class Student:
    school = "ABC College"

    @classmethod
    def change_school(cls, name):
        cls.school = name


Student.change_school("XYZ College")

print(Student.school)


# 7. Static Methods
class MathOperations:

    @staticmethod
    def square(number):
        return number ** 2


print(MathOperations.square(5))


# 8. Inheritance
class Animal:
    def eat(self):
        print("Animal is eating")


class Dog(Animal):
    def bark(self):
        print("Dog is barking")


dog = Dog()

dog.eat()
dog.bark()


# 9. Multilevel Inheritance
class Grandparent:
    def house(self):
        print("Grandparent's house")


class Parent(Grandparent):
    def car(self):
        print("Parent's car")


class Child(Parent):
    def bike(self):
        print("Child's bike")


child = Child()

child.house()
child.car()
child.bike()


# 10. Multiple Inheritance
class Father:
    def skills1(self):
        print("Programming")


class Mother:
    def skills2(self):
        print("Communication")


class Child(Father, Mother):
    pass


child = Child()

child.skills1()
child.skills2()


# 11. Method Overriding
class Animal:
    def sound(self):
        print("Animal makes a sound")


class Dog(Animal):
    def sound(self):
        print("Dog barks")


dog = Dog()
dog.sound()


# 12. Encapsulation
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def get_balance(self):
        return self.__balance


account = BankAccount(1000)

account.deposit(500)

print("Balance:", account.get_balance())


# 13. Polymorphism
class Cat:
    def sound(self):
        print("Meow")


class Dog:
    def sound(self):
        print("Bark")


for animal in [Cat(), Dog()]:
    animal.sound()


# 14. Abstraction
from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def area(self):
        pass


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


rectangle = Rectangle(10, 5)

print("Area:", rectangle.area())


# 15. Special Methods (Dunder Methods)
class Book:
    def __init__(self, title):
        self.title = title

    def __str__(self):
        return self.title


book = Book("Python Programming")

print(book)


# 16. Property Decorator
class Person:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value:
            raise ValueError("Name cannot be empty")

        self._name = value


person = Person("Manjiri")

print(person.name)

person.name = "Rahul"

print(person.name)
