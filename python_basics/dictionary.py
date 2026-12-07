
# 1. Creating a dictionary
student = {
    "name": "Imran",
    "age": 20,
    "branch": "AIML"
}
print(student)

# 2. Empty dictionary
data = {}
print(data)

# 3. Accessing values using keys
print(student["name"])
print(student["age"])

# 4. Accessing using get()
print(student.get("name"))
print(student.get("marks", 0))

# 5. Adding new elements
student["college"] = "MBU"
print(student)

# 6. Updating values
student["age"] = 21
print(student)

# 7. Updating multiple values
student.update({"age": 20, "marks": 90})
print(student)

# 8. Removing elements using pop()
student.pop("age")
print(student)

# 9. Removing last inserted item using popitem()
student.popitem()
print(student)

# 10. Deleting a specific key
del student["branch"]
print(student)

# 11. Clearing dictionary
student.clear()
print(student)

# 12. Getting all keys
student = {"name": "Imran", "age": 20, "marks": 90}
print(student.keys())

# 13. Getting all values
print(student.values())

# 14. Getting key-value pairs
print(student.items())

# 15. Checking whether key exists
print("name" in student)
print("salary" not in student)

# 16. Finding dictionary length
print(len(student))

# 17. Iterating through keys
for key in student:
    print(key)

# 18. Iterating through values
for value in student.values():
    print(value)

# 19. Iterating through keys and values
for key, value in student.items():
    print(key, value)

# 20. Copying a dictionary
new_student = student.copy()
print(new_student)

# 21. Merging two dictionaries
a = {"name": "Imran", "age": 20}
b = {"branch": "AIML", "marks": 90}

a.update(b)
print(a)

# 22. Nested dictionary
students = {
    "student1": {
        "name": "Imran",
        "age": 20
    },
    "student2": {
        "name": "Rahul",
        "age": 21
    }
}

print(students["student1"]["name"])
print(students["student2"]["age"])

# 23. Dictionary comprehension
squares = {x: x*x for x in range(1, 6)}
print(squares)

# 24. Dictionary comprehension with condition
even = {x: x*x for x in range(1, 11) if x % 2 == 0}
print(even)

# 25. Creating dictionary using zip()
names = ["Imran", "Rahul", "Aman"]
marks = [90, 85, 80]

result = dict(zip(names, marks))
print(result)

# 26. Creating dictionary using fromkeys()
keys = ["name", "age", "branch"]

data = dict.fromkeys(keys, "Unknown")
print(data)

# 27. Taking dictionary input from user
n = int(input("Enter number of students: "))

students = {}

for i in range(n):
    name = input("Enter name: ")
    marks = int(input("Enter marks: "))
    students[name] = marks

print(students)

# 28. Finding maximum value
marks = {"Imran": 90, "Rahul": 85, "Aman": 95}

print(max(marks.values()))

# 29. Finding student with highest marks
topper = max(marks, key=marks.get)
print("Topper:", topper)

# 30. Sorting dictionary by keys
data = {"c": 30, "a": 10, "b": 20}

sorted_data = dict(sorted(data.items()))
print(sorted_data)

# 31. Sorting dictionary by values
sorted_data = dict(sorted(data.items(), key=lambda x: x[1]))
print(sorted_data)
