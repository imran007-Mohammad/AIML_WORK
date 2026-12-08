
# 1. Basic Abstraction

from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):

    def sound(self):
        print("Dog barks")

obj = Dog()
obj.sound()


# 2. Abstract class with multiple methods

from abc import ABC, abstractmethod

class Vehicle(ABC):

    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass

class Car(Vehicle):

    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")

obj = Car()
obj.start()
obj.stop()


# 3. Abstraction with constructor

from abc import ABC, abstractmethod

class Employee(ABC):

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def salary(self):
        pass

class Developer(Employee):

    def salary(self):
        print(self.name, "earns 50000")

obj = Developer("Imran")
obj.salary()


# 4. Abstraction with multiple child classes

from abc import ABC, abstractmethod

class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        print("Circle area:", 3.14 * self.radius ** 2)

class Rectangle(Shape):

    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        print("Rectangle area:", self.length * self.breadth)

c = Circle(5)
r = Rectangle(10, 5)

c.area()
r.area()


# 5. Practical example - Payment system

from abc import ABC, abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

class UPI(Payment):

    def pay(self, amount):
        print("Paid", amount, "using UPI")

class Card(Payment):

    def pay(self, amount):
        print("Paid", amount, "using Card")

p1 = UPI()
p2 = Card()

p1.pay(1000)
p2.pay(2000)


# 6. Cannot create object of abstract class

from abc import ABC, abstractmethod

class Bank(ABC):

    @abstractmethod
    def interest(self):
        pass

# obj = Bank()  # TypeError


class SBI(Bank):

    def interest(self):
        print("Interest rate is 7%")

obj = SBI()
obj.interest()
