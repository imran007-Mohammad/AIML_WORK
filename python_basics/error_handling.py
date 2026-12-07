
# 1. Basic Exception Handling
# try contains code that may cause an error.
# except handles the error.

try:
    a = 10
    b = 0
    print(a / b)
except:
    print("An error occurred")


# 2. Handling Specific Exceptions
# ZeroDivisionError occurs when dividing by zero.
# ValueError occurs when converting invalid input.

try:
    num = int(input("Enter a number: "))
    print(10 / num)

except ZeroDivisionError:
    print("Cannot divide by zero")

except ValueError:
    print("Enter a valid integer")


# 3. Multiple Exceptions
# Multiple exceptions can be handled separately.

try:
    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))
    print(a / b)

except (ValueError, ZeroDivisionError) as e:
    print("Error:", e)


# 4. Using else
# else executes only when no exception occurs.

try:
    num = int(input("Enter a number: "))
    result = num * 2

except ValueError:
    print("Invalid input")

else:
    print("Result:", result)


# 5. Using finally
# finally always executes whether an error occurs or not.

try:
    num = int(input("Enter a number: "))
    print(10 / num)

except ZeroDivisionError:
    print("Cannot divide by zero")

finally:
    print("Program completed")


# 6. Raising an Exception
# raise is used to generate an exception manually.

age = 15

try:
    if age < 18:
        raise ValueError("Age must be 18 or above")
    print("Eligible")

except ValueError as e:
    print(e)


# 7. Custom Exceptions
# We can create our own exception using a class.
# Custom exceptions should inherit from Exception.

class InvalidAgeError(Exception):
    pass

try:
    age = int(input("Enter age: "))

    if age < 18:
        raise InvalidAgeError("Invalid age")

    print("Valid age")

except InvalidAgeError as e:
    print(e)


# 8. Exception Object
# "as e" stores the exception message in variable e.

try:
    print(10 / 0)

except Exception as e:
    print("Error message:", e)


# 9. File Handling Exception
# FileNotFoundError occurs when a file does not exist.

try:
    file = open("sample.txt", "r")
    print(file.read())
    file.close()

except FileNotFoundError:
    print("File not found")


# 10. IndexError
# Occurs when accessing an invalid list index.

try:
    numbers = [10, 20, 30]
    print(numbers[5])

except IndexError:
    print("Invalid list index")


# 11. KeyError
# Occurs when accessing a dictionary key that does not exist.

try:
    student = {"name": "Imran", "age": 20}
    print(student["marks"])

except KeyError:
    print("Key not found")


# 12. TypeError
# Occurs when an operation uses incompatible data types.

try:
    result = 10 + "Python"
    print(result)

except TypeError:
    print("Invalid data types")


# 13. NameError
# Occurs when using an undefined variable.

x=10
try:
    print(x)

except NameError:
    print("Variable is not defined")


# 14. Nested Exception Handling
# A try-except block can be placed inside another try block.

try:
    num = int(input("Enter a number: "))

    try:
        print(100 / num)

    except ZeroDivisionError:
        print("Cannot divide by zero")

except ValueError:
    print("Enter a valid integer")


# 15. Creating and Raising Different Errors

try:
    marks = int(input("Enter marks: "))

    if marks < 0 or marks > 100:
        raise ValueError("Marks must be between 0 and 100")

    print("Marks:", marks)

except ValueError as e:
    print("Error:", e)
