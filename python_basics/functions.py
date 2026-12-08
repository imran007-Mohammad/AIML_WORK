
# 1. Simple function
def greet():
    print("Hello World")

greet()


# 2. Function with parameters
def add(a, b):
    print("Sum:", a + b)

add(10, 20)


# 3. Function with return value
def multiply(a, b):
    return a * b

result = multiply(5, 4)
print("Product:", result)


# 4. Function with default arguments
def greet(name="Imran"):
    print("Hello", name)

greet()
greet("Rahul")


# 5. Keyword arguments
def student(name, age):
    print("Name:", name)
    print("Age:", age)

student(age=20, name="Imran")


# 6. Positional arguments
def subtract(a, b):
    print(a - b)

subtract(20, 10)


# 7. Variable-length arguments (*args)
def total(*numbers):
    print("Sum:", sum(numbers))

total(10, 20)
total(10, 20, 30, 40)


# 8. Variable-length keyword arguments (**kwargs)
def details(**data):
    for key, value in data.items():
        print(key, value)

details(name="Imran", age=20, branch="AIML")


# 9. Lambda function
square = lambda x: x * x

print("Square:", square(5))


# 10. Lambda with multiple arguments
add = lambda a, b: a + b

print("Sum:", add(10, 20))


# 11. Recursive function
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print("Factorial:", factorial(5))


# 12. Function returning multiple values
def calculate(a, b):
    return a + b, a - b, a * b

s, d, m = calculate(10, 5)

print("Sum:", s)
print("Difference:", d)
print("Product:", m)


# 13. Function with conditional statements
def check_even(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check_even(10))


# 14. Function with loops
def print_numbers(n):
    for i in range(1, n + 1):
        print(i)

print_numbers(5)


# 15. Nested function
def outer():
    print("Outer function")

    def inner():
        print("Inner function")

    inner()

outer()


# 16. Global variable
x = 100

def display():
    print("Global value:", x)

display()


# 17. Local variable
def show():
    y = 50
    print("Local value:", y)

show()


# 18. Using global keyword
count = 0

def update():
    global count
    count += 1

update()
print("Count:", count)


# 19. Function documentation (Docstring)
def square(num):
    """Returns the square of a number."""
    return num * num

print(square(5))
print(square.__doc__)


# 20. Built-in functions
numbers = [10, 20, 30, 40]

print(len(numbers))
print(sum(numbers))
print(max(numbers))
print(min(numbers))
print(sorted(numbers))


# 21. map() with lambda
numbers = [1, 2, 3, 4, 5]

squares = list(map(lambda x: x * x, numbers))

print(squares)


# 22. filter() with lambda
numbers = [1, 2, 3, 4, 5, 6]

even = list(filter(lambda x: x % 2 == 0, numbers))

print(even)


# 23. Function as an argument
def calculate(operation, a, b):
    return operation(a, b)

def add(a, b):
    return a + b

print(calculate(add, 10, 20))
