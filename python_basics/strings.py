
# 1. Creating Strings
s1 = 'Hello'
s2 = "Python"
s3 = """Welcome to Python"""

print(s1)
print(s2)
print(s3)


# 2. Accessing Characters (Indexing)
s = "Python"

print(s[0])
print(s[1])
print(s[-1])
print(s[-2])


# 3. String Slicing
s = "Programming"

print(s[0:4])
print(s[2:6])
print(s[:5])
print(s[5:])
print(s[::-1])


# 4. String Length
s = "Python"
print(len(s))


# 5. String Concatenation
a = "Hello"
b = "World"

print(a + " " + b)


# 6. String Repetition
s = "Hi "
print(s * 3)


# 7. Membership Operators
s = "Python Programming"

print("Python" in s)
print("Java" not in s)


# 8. Changing Case
s = "hello python"

print(s.upper())
print(s.lower())
print(s.capitalize())
print(s.title())
print(s.swapcase())


# 9. Removing Spaces
s = "  Python  "

print(s.strip())
print(s.lstrip())
print(s.rstrip())


# 10. Searching in Strings
s = "Python Programming"

print(s.find("Pro"))
print(s.index("Python"))
print(s.count("m"))


# 11. Replacing Strings
s = "I like Java"

print(s.replace("Java", "Python"))


# 12. Checking String Content
s = "Python123"

print(s.isalpha())
print(s.isdigit())
print(s.isalnum())
print(s.islower())
print(s.isupper())
print(s.isspace())


# 13. Splitting Strings
s = "apple,banana,mango"

print(s.split(","))


# 14. Joining Strings
words = ["Python", "is", "easy"]

print(" ".join(words))


# 15. String Formatting (f-string)
name = "Imran"
age = 20

print(f"My name is {name} and my age is {age}")


# 16. Escape Characters
print("Hello\nWorld")
print("Hello\tPython")
print("He said \"Hello\"")


# 17. Checking Start and End
s = "Python Programming"

print(s.startswith("Python"))
print(s.endswith("Programming"))


# 18. Reversing a String
s = "Python"

print(s[::-1])


# 19. Comparing Strings
a = "apple"
b = "banana"

print(a == b)
print(a != b)
print(a < b)


# 20. Strings are Immutable
s = "Python"

# s[0] = "J"  # Error: Strings cannot be changed directly

s = "J" + s[1:]
print(s)
