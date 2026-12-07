
# 1. Basic Encapsulation

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)

s = Student("Imran", 20)
s.display()


# 2. Public Members

class Student:

    def __init__(self):
        self.name = "Imran"
        self.age = 20

s = Student()

print(s.name)
print(s.age)

s.name = "Rahul"
print(s.name)


# 3. Protected Members (_)

class Student:

    def __init__(self):
        self._name = "Imran"

    def display(self):
        print(self._name)

s = Student()
s.display()

print(s._name)  # Accessible, but intended for internal use


# 4. Private Members (__)

class Student:

    def __init__(self):
        self.__marks = 90

    def display(self):
        print("Marks:", self.__marks)

s = Student()
s.display()

# print(s.__marks)  # AttributeError


# 5. Getter Method

class Student:

    def __init__(self):
        self.__marks = 90

    def get_marks(self):
        return self.__marks

s = Student()
print(s.get_marks())


# 6. Setter Method

class Student:

    def __init__(self):
        self.__marks = 90

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")

    def get_marks(self):
        return self.__marks

s = Student()

print(s.get_marks())

s.set_marks(95)
print(s.get_marks())

s.set_marks(150)


# 7. Encapsulation with Constructor

class Employee:

    def __init__(self, name, salary):
        self.__name = name
        self.__salary = salary

    def display(self):
        print("Name:", self.__name)
        print("Salary:", self.__salary)

e = Employee("Imran", 50000)
e.display()


# 8. Name Mangling

class Student:

    def __init__(self):
        self.__name = "Imran"

s = Student()

print(s._Student__name)


# 9. Using @property

class Student:

    def __init__(self, marks):
        self.__marks = marks

    @property
    def marks(self):
        return self.__marks

    @marks.setter
    def marks(self, value):
        if 0 <= value <= 100:
            self.__marks = value
        else:
            print("Invalid marks")

s = Student(90)

print(s.marks)

s.marks = 95
print(s.marks)


# 10. Practical Example - Bank Account

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Amount deposited")

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
            print("Amount withdrawn")
        else:
            print("Insufficient balance or invalid amount")

    def get_balance(self):
        return self.__balance

account = BankAccount(10000)

account.deposit(2000)
account.withdraw(3000)

print("Balance:", account.get_balance())
