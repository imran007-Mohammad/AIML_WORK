
# Python Collections Module
# Provides specialized data structures for storing and managing data.

from collections import Counter, defaultdict, deque, namedtuple, OrderedDict, ChainMap


# --------------------------------------------------
# 1. COUNTER
# --------------------------------------------------
# Counter counts how many times each element occurs.
# It stores elements as dictionary keys and frequencies as values.

numbers = [1, 2, 2, 3, 3, 3, 4, 4]

count = Counter(numbers)

print("COUNTER")
print(count)                       # Frequency of every element
print(count[3])                    # Count of element 3
print(count.most_common(2))        # Two most frequently occurring elements


# --------------------------------------------------
# 2. DEFAULTDICT
# --------------------------------------------------
# defaultdict automatically creates a default value
# when we access a key that does not exist.
# list means missing keys get an empty list.

students = defaultdict(list)

students["A"].append("Imran")
students["A"].append("Rahul")
students["B"].append("Aman")

print("\nDEFAULTDICT")
print(dict(students))
print(students["C"])               # Creates an empty list for C


# --------------------------------------------------
# 3. DEQUE
# --------------------------------------------------
# Deque means Double Ended Queue.
# We can insert and delete elements from both ends.

queue = deque([10, 20, 30])

queue.append(40)                   # Insert element at right
queue.appendleft(5)                # Insert element at left

print("\nDEQUE")
print(queue)

queue.pop()                        # Remove element from right
queue.popleft()                    # Remove element from left

print(queue)


# --------------------------------------------------
# 4. NAMEDTUPLE
# --------------------------------------------------
# namedtuple creates a tuple with named fields.
# We can access values using field names instead of indexes.
# Like regular tuples, its values cannot be changed.

Student = namedtuple("Student", ["name", "age", "branch"])

s1 = Student("Imran", 19, "AIML")

print("\nNAMEDTUPLE")
print(s1)
print(s1.name)                     # Access name
print(s1.age)                      # Access age
print(s1.branch)                   # Access branch


# --------------------------------------------------
# 5. ORDEREDDICT
# --------------------------------------------------
# OrderedDict is a dictionary that remembers insertion order.
# Modern Python dictionaries also preserve insertion order.
# OrderedDict additionally supports operations like move_to_end().

data = OrderedDict()

data["name"] = "Imran"
data["age"] = 19
data["branch"] = "AIML"

data.move_to_end("name")           # Move name to the last position

print("\nORDEREDDICT")
print(data)


# --------------------------------------------------
# 6. CHAINMAP
# --------------------------------------------------
# ChainMap combines multiple dictionaries into one view.
# We can access values from all dictionaries through one object.
# If the same key exists in multiple dictionaries,
# the first dictionary gets priority.

dict1 = {"name": "Imran", "age": 19}
dict2 = {"branch": "AIML", "college": "MBU"}

combined = ChainMap(dict1, dict2)

print("\nCHAINMAP")
print(combined)
print(combined["name"])            # Access value from dict1
print(combined["college"])         # Access value from dict2

# --------------------------------------------------
# END OF PYTHON COLLECTIONS
# --------------------------------------------------
