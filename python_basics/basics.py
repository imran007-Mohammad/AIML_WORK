#creating variables:
name="Imran"
number=34
price=10.9909
print(f"name ={name}, number={number}, price={price}")

#type casting--->int(),float(),str()
num=123
print(type(num))
s=str(num)
print(type(s))
f=float(num)
print(type(f))
new_num=int(f)
print(type(new_num))

#input and output

# 1. Basic output
print("Hello World")
print(100)
print(10.5)

# 2. Multiple values in output
print("Name:", "Imran", "Age:", 20)

# 3. Taking string input
name = input("Enter your name: ")
print("Name:", name)

# 4. Taking integer input
age = int(input("Enter your age: "))
print("Age:", age)

# 5. Taking float input
price = float(input("Enter price: "))
print("Price:", price)

# 6. Taking multiple inputs in one line
a, b = input("Enter two values: ").split()
print(a, b)

# 7. Taking multiple integer inputs
x, y = map(int, input("Enter two numbers: ").split())
print("Sum:", x + y)

# 8. Taking multiple float inputs
p, q = map(float, input("Enter two decimal values: ").split())
print("Sum:", p + q)

# 9. Taking list input
numbers = list(map(int, input("Enter numbers: ").split()))
print("List:", numbers)

# 10. Taking character input
ch = input("Enter a character: ")[0]
print("Character:", ch)

# 11. Taking single word input
word = input("Enter a word: ")
print("Word:", word)

# 12. Taking full sentence input
sentence = input("Enter a sentence: ")
print("Sentence:", sentence)

# 13. Taking boolean input
value = input("Enter True or False: ")
boolean_value = value.lower() == "true"
print("Boolean:", boolean_value)

# 14. Output using f-string
name = "Imran"
age = 20
print(f"My name is {name} and I am {age} years old")

# 15. Output using format()
print("My name is {} and I am {} years old".format(name, age))

# 16. Output with separator
print("Python", "Java", "C++", sep=" | ")

# 17. Output with end
print("Hello", end=" ")
print("World")

# 18. Formatted decimal output
num = 12.56789
print(f"{num:.2f}")

# 19. ASCII character input
ch = input("Enter a character: ")
print("ASCII:", ord(ch))

# 20. ASCII to character
n = int(input("Enter ASCII value: "))
print("Character:", chr(n))

