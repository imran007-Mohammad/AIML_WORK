
# 1. Creating a list
numbers = [10, 20, 30, 40, 50]
print(numbers)

# 2. Different data types
data = [10, "Python", 20.5, True]
print(data)

# 3. Empty list
arr = []
print(arr)

# 4. Accessing elements (Indexing)
numbers = [10, 20, 30, 40, 50]

print(numbers[0])
print(numbers[2])
print(numbers[-1])
print(numbers[-2])

# 5. Slicing
print(numbers[1:4])
print(numbers[:3])
print(numbers[2:])
print(numbers[::-1])

# 6. Updating elements
numbers[0] = 100
print(numbers)

# 7. Adding elements
numbers.append(60)
print(numbers)

numbers.insert(1, 15)
print(numbers)

numbers.extend([70, 80])
print(numbers)

# 8. Removing elements
numbers.remove(30)
print(numbers)

numbers.pop()
print(numbers)

numbers.pop(0)
print(numbers)

del numbers[1]
print(numbers)

# 9. Clearing a list
numbers.clear()
print(numbers)

# 10. Length of list
arr = [10, 20, 30, 40]
print(len(arr))

# 11. Searching elements
arr = [10, 20, 30, 40]

print(20 in arr)
print(50 not in arr)
print(arr.index(30))
print(arr.count(10))

# 12. Sorting
arr = [40, 10, 30, 20]

arr.sort()
print(arr)

arr.sort(reverse=True)
print(arr)

# 13. Reverse a list
arr.reverse()
print(arr)

# 14. Minimum, maximum and sum
arr = [10, 20, 30, 40]

print(min(arr))
print(max(arr))
print(sum(arr))

# 15. Copying a list
a = [10, 20, 30]

b = a.copy()
print(b)

# 16. Joining two lists
a = [1, 2, 3]
b = [4, 5, 6]

c = a + b
print(c)

# 17. Repeating a list
arr = [1, 2]

print(arr * 3)

# 18. Iterating through a list
arr = [10, 20, 30, 40]

for i in arr:
    print(i)

# 19. Iterating using index
for i in range(len(arr)):
    print(i, arr[i])

# 20. Using enumerate()
for index, value in enumerate(arr):
    print(index, value)

# 21. Nested lists (2D list)
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(matrix[0])
print(matrix[1][2])

# 22. Nested list traversal
for row in matrix:
    for value in row:
        print(value, end=" ")
    print()

# 23. List comprehension
squares = [x*x for x in range(1, 6)]
print(squares)

# 24. List comprehension with condition
even = [x for x in range(1, 11) if x % 2 == 0]
print(even)

# 25. Convert string into list
text = "Python"
letters = list(text)
print(letters)

# 26. Convert list into string
words = ["Hello", "World"]
result = " ".join(words)
print(result)

# 27. Taking list input from user
arr = list(map(int, input("Enter numbers: ").split()))
print(arr)

# 28. Finding second largest element
arr = [10, 50, 30, 40, 20]

unique = sorted(set(arr))

if len(unique) >= 2:
    print("Second largest:", unique[-2])
else:
    print("Second largest does not exist")

# 29. Sum of list elements using loop
arr = [10, 20, 30, 40]
total = 0

for i in arr:
    total += i

print("Sum:", total)

# 30. Removing duplicates
arr = [1, 2, 2, 3, 3, 4]

result = list(dict.fromkeys(arr))
print(result)
