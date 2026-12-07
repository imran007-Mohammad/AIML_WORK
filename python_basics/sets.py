
# 1. Creating a set
numbers = {10, 20, 30, 40, 50}
print(numbers)

# 2. Empty set
s = set()
print(s)

# 3. Set with duplicate elements
s = {10, 20, 10, 30, 20}
print(s)  # Duplicates removed

# 4. Set with different data types
data = {10, "Python", 20.5, True}
print(data)

# 5. Adding one element
s = {10, 20, 30}
s.add(40)
print(s)

# 6. Adding multiple elements
s.update([50, 60, 70])
print(s)

# 7. Removing an element using remove()
s.remove(20)
print(s)

# 8. Removing an element using discard()
s.discard(100)  # No error if absent
print(s)

# 9. Removing an arbitrary element
s.pop()
print(s)

# 10. Clearing a set
s.clear()
print(s)

# 11. Finding length
s = {10, 20, 30, 40}
print(len(s))

# 12. Checking element existence
print(20 in s)
print(50 not in s)

# 13. Iterating through a set
for i in s:
    print(i)

# 14. Union of two sets
a = {1, 2, 3}
b = {3, 4, 5}

print(a.union(b))
print(a | b)

# 15. Intersection of two sets
print(a.intersection(b))
print(a & b)

# 16. Difference of two sets
print(a.difference(b))
print(a - b)

# 17. Symmetric difference
print(a.symmetric_difference(b))
print(a ^ b)

# 18. Updating union
a = {1, 2, 3}
b = {3, 4, 5}

a.update(b)
print(a)

# 19. Updating intersection
a = {1, 2, 3, 4}
b = {3, 4, 5}

a.intersection_update(b)
print(a)

# 20. Updating difference
a = {1, 2, 3, 4}
b = {3, 4, 5}

a.difference_update(b)
print(a)

# 21. Subset
a = {1, 2}
b = {1, 2, 3, 4}

print(a.issubset(b))

# 22. Superset
print(b.issuperset(a))

# 23. Disjoint sets
a = {1, 2, 3}
b = {4, 5, 6}

print(a.isdisjoint(b))

# 24. Copying a set
a = {10, 20, 30}
b = a.copy()

print(b)

# 25. Converting list into set
arr = [1, 2, 2, 3, 3, 4]

s = set(arr)
print(s)

# 26. Converting set into list
s = {10, 20, 30}

arr = list(s)
print(arr)

# 27. Set comprehension
squares = {x*x for x in range(1, 6)}
print(squares)

# 28. Set comprehension with condition
even = {x for x in range(1, 11) if x % 2 == 0}
print(even)

# 29. Finding common elements in two lists
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]

common = set(a) & set(b)
print(common)

# 30. Removing duplicates from a list
arr = [10, 20, 20, 30, 30, 40]

result = list(set(arr))
print(result)

# 31. Frozenset (Immutable set)
s = frozenset([10, 20, 30])
print(s)

# s.add(40)  # AttributeError
