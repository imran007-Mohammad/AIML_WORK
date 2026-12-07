
# 1. Simple for loop
for i in range(5):
    print(i)


# 2. For loop with starting and ending values
for i in range(1, 6):
    print(i)


# 3. For loop with step value
for i in range(2, 11, 2):
    print(i)


# 4. Reverse for loop
for i in range(10, 0, -1):
    print(i)


# 5. Simple while loop
i = 1

while i <= 5:
    print(i)
    i += 1


# 6. Reverse while loop
i = 5

while i >= 1:
    print(i)
    i -= 1


# 7. Nested for loop
for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)


# 8. Nested loop - Pattern printing
for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()


# 9. Break statement
for i in range(1, 10):
    if i == 5:
        break
    print(i)


# 10. Continue statement
for i in range(1, 6):
    if i == 3:
        continue
    print(i)


# 11. Pass statement
for i in range(1, 6):
    if i == 3:
        pass
    print(i)


# 12. Using else with for loop
for i in range(1, 6):
    print(i)
else:
    print("Loop completed")


# 13. Using else with while loop
i = 1

while i <= 3:
    print(i)
    i += 1
else:
    print("Loop completed")


# 14. Iterating through a string
name = "Python"

for ch in name:
    print(ch)


# 15. Iterating through a list
numbers = [10, 20, 30, 40]

for num in numbers:
    print(num)


# 16. Using enumerate()
fruits = ["Apple", "Banana", "Mango"]

for index, fruit in enumerate(fruits):
    print(index, fruit)


# 17. Using range() with list
numbers = list(range(1, 6))
print(numbers)


# 18. Sum of first N natural numbers
n = 5
total = 0

for i in range(1, n + 1):
    total += i

print("Sum:", total)


# 19. Multiplication table
n = 5

for i in range(1, 11):
    print(n, "x", i, "=", n * i)


# 20. Factorial using loop
n = 5
fact = 1

for i in range(1, n + 1):
    fact *= i

print("Factorial:", fact)


# 21. Iterating through dictionary
student = {"name": "Imran", "age": 20, "branch": "AIML"}

for key, value in student.items():
    print(key, value)


# 22. Looping through two lists using zip()
names = ["Imran", "Rahul", "Aman"]
marks = [90, 85, 80]

for name, mark in zip(names, marks):
    print(name, mark)


# 23. Infinite loop (example with exit condition)
i = 1

while True:
    print(i)
    i += 1

    if i > 5:
        break
