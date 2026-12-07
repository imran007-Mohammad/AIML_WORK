
# 1. Function Polymorphism
print(len("Python"))
print(len([10, 20, 30]))
print(len((1, 2, 3)))


# 2. Built-in Operator Polymorphism
print(10 + 20)
print("Hello " + "World")
print([1, 2] + [3, 4])


# 3. Method Overriding
class Animal:
    def sound(self):
        print("Animal makes sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

d = Dog()
c = Cat()

d.sound()
c.sound()


# 4. Method Overloading (Using Default Arguments)
class Calculator:
    def add(self, a, b=0, c=0):
        print(a + b + c)

obj = Calculator()
obj.add(10)
obj.add(10, 20)
obj.add(10, 20, 30)


# 5. Operator Overloading
class Number:
    def __init__(self, value):
        self.value = value

    def __add__(self, other):
        return self.value + other.value

n1 = Number(10)
n2 = Number(20)

print(n1 + n2)


# 6. Duck Typing
class Dog:
    def sound(self):
        print("Dog barks")

class Cat:
    def sound(self):
        print("Cat meows")

def make_sound(animal):
    animal.sound()

make_sound(Dog())
make_sound(Cat())


# 7. Polymorphism with Inheritance
class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def area(self):
        print("Rectangle area:", 10 * 20)

class Square(Shape):
    def area(self):
        print("Square area:", 10 * 10)

shapes = [Rectangle(), Square()]

for shape in shapes:
    shape.area()
