
# 1. Arithmetic Operators
a = 10
b = 3

print(a + b)   # Addition = 13
print(a - b)   # Subtraction = 7
print(a * b)   # Multiplication = 30
print(a / b)   # Division = 3.333
print(a // b)  # Floor Division = 3
print(a % b)   # Modulus = 1
print(a ** b)  # Exponentiation = 1000


# 2. Comparison Operators
a = 10
b = 5

print(a == b)  # Equal = False
print(a != b)  # Not equal = True
print(a > b)   # Greater than = True
print(a < b)   # Less than = False
print(a >= b)  # Greater or equal = True
print(a <= b)  # Less or equal = False


# 3. Assignment Operators
x = 10

x += 5
print(x)  # 15

x -= 3
print(x)  # 12

x *= 2
print(x)  # 24

x /= 4
print(x)  # 6.0

x //= 2
print(x)  # 3.0

x %= 2
print(x)  # 1.0

x **= 3
print(x)  # 1.0


# 4. Logical Operators
a = 10
b = 5

print(a > 5 and b < 10)  # True
print(a > 15 or b < 10)  # True
print(not(a > 5))        # False


# 5. Bitwise Operators
a = 10
b = 3

print(a & b)   # AND = 2
print(a | b)   # OR = 11
print(a ^ b)   # XOR = 9
print(~a)      # NOT = -11
print(a << 1)  # Left shift = 20
print(a >> 1)  # Right shift = 5


# 6. Membership Operators
numbers = [10, 20, 30, 40]

print(20 in numbers)      # True
print(50 not in numbers)  # True


# 7. Identity Operators
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)      # True
print(a is c)      # False
print(a is not c)  # True


# 8. Conditional Expression (Ternary Operator)
age = 20

result = "Adult" if age >= 18 else "Minor"
print(result)  # Adult
