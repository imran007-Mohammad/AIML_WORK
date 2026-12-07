
# 1. Creating a tuple
numbers = (10, 20, 30, 40, 50)
print(numbers)

# 2. Different data types
data = (10, "Python", 20.5, True)
print(data)

# 3. Empty tuple
t = ()
print(t)

# 4. Single element tuple
t = (10,)
print(t)

# 5. Tuple without parentheses
t = 10, 20, 30
print(t)

# 6. Accessing elements (Indexing)
t = (10, 20, 30, 40, 50)

print(t[0])
print(t[2])
print(t[-1])
print(t[-2])

# 7. Slicing
print(t[1:4])
print(t[:3])
print(t[2:])
print(t[::-1])

# 8. Length of tuple
print(len(t))

# 9. Counting elements
t = (10, 20, 10, 30, 10)

print(t.count(10))

# 10. Finding index
print(t.index(30))

# 11. Checking elements
print(20 in t)
print(50 not in t)

# 12. Joining two tuples
a = (1, 2, 3)
b = (4, 5, 6)

c = a + b
print(c)

# 13. Repeating a tuple
t = (1, 2)

print(t * 3)

# 14. Iterating through tuple
t = (10, 20, 30, 40)

for i in t:
    print(i)

# 15. Iterating using index
for i in range(len(t)):
    print(i, t[i])

# 16. Using enumerate()
for index, value in enumerate(t):
    print(index, value)

# 17. Tuple packing
student = "Imran", 20, "AIML"
print(student)

# 18. Tuple unpacking
name, age, branch = student

print(name)
print(age)
print(branch)

# 19. Extended unpacking
numbers = (10, 20, 30, 40, 50)

a, *b, c = numbers

print(a)
print(b)
print(c)

# 20. Converting list into tuple
arr = [10, 20, 30, 40]

t = tuple(arr)
print(t)

# 21. Converting tuple into list
t = (10, 20, 30, 40)

arr = list(t)
print(arr)

# 22. Minimum, maximum and sum
t = (10, 20, 30, 40)

print(min(t))
print(max(t))
print(sum(t))

# 23. Nested tuples
t = ((1, 2), (3, 4), (5, 6))

print(t[0])
print(t[1][1])

# 24. Tuple containing a list
t = (10, 20, [30, 40])

t[2].append(50)
print(t)

# 25. Taking tuple input from user
numbers = tuple(map(int, input("Enter numbers: ").split()))
print(numbers)

# 26. Comparing tuples
a = (1, 2, 3)
b = (1, 2, 4)

print(a == b)
print(a < b)

# 27. Deleting a tuple
t = (10, 20, 30)
del t

# print(t)  # NameError
