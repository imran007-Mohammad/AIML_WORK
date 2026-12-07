
# 1. Single Inheritance
class Parent:
    def display(self):
        print("Parent class")

class Child(Parent):
    def show(self):
        print("Child class")

obj = Child()
obj.display()
obj.show()


# 2. Multiple Inheritance
class Father:
    def father(self):
        print("Father class")

class Mother:
    def mother(self):
        print("Mother class")

class Son(Father, Mother):
    pass

s = Son()
s.father()
s.mother()


# 3. Multilevel Inheritance
class A:
    def method1(self):
        print("Class A")

class B(A):
    def method2(self):
        print("Class B")

class C(B):
    def method3(self):
        print("Class C")

obj = C()
obj.method1()
obj.method2()
obj.method3()


# 4. Hierarchical Inheritance
class Animal:
    def sound(self):
        print("Animals make sounds")

class Dog(Animal):
    pass

class Cat(Animal):
    pass

d = Dog()
c = Cat()
d.sound()
c.sound()


# 5. Hybrid Inheritance
class A:
    def display(self):
        print("Class A")

class B(A):
    pass

class C(A):
    pass

class D(B, C):
    pass

obj = D()
obj.display()


# 6. super() Keyword
class Parent:
    def __init__(self):
        print("Parent constructor")

class Child(Parent):
    def __init__(self):
        super().__init__()
        print("Child constructor")

obj = Child()


# 7. Method Overriding
class Parent:
    def show(self):
        print("Parent method")

class Child(Parent):
    def show(self):
        print("Child method")

obj = Child()
obj.show()


# 8. Constructor Inheritance
class Student:
    def __init__(self, name):
        self.name = name

class Details(Student):
    def display(self):
        print("Name:", self.name)

obj = Details("Imran")
obj.display()


# 9. isinstance()
print(isinstance(obj, Details))


# 10. issubclass()
print(issubclass(Details, Student))
