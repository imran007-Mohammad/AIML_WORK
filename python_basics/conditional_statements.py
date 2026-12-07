
# 1. Simple if statement
age = 20

if age >= 18:
    print("Eligible to vote")


# 2. if-else statement
age = 16

if age >= 18:
    print("Adult")
else:
    print("Minor")


# 3. if-elif-else statement
marks = 85

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")


# 4. Nested if statement
age = 20
has_id = True

if age >= 18:
    if has_id:
        print("Entry allowed")
    else:
        print("ID required")
else:
    print("Underage")


# 5. Multiple conditions using AND
age = 22
marks = 80

if age >= 18 and marks >= 50:
    print("Eligible")
else:
    print("Not eligible")


# 6. Multiple conditions using OR
day = "Sunday"

if day == "Saturday" or day == "Sunday":
    print("Holiday")
else:
    print("Working day")


# 7. Using NOT
is_raining = False

if not is_raining:
    print("Go outside")
else:
    print("Stay inside")


# 8. Checking positive, negative or zero
num = -5

if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")


# 9. Even or odd
num = 10

if num % 2 == 0:
    print("Even")
else:
    print("Odd")


# 10. Largest of two numbers
a = 20
b = 30

if a > b:
    print("A is largest")
elif b > a:
    print("B is largest")
else:
    print("Both are equal")


# 11. Largest of three numbers
a = 10
b = 25
c = 15

if a >= b and a >= c:
    print("A is largest")
elif b >= a and b >= c:
    print("B is largest")
else:
    print("C is largest")


# 12. Conditional expression (Ternary)
age = 20

result = "Adult" if age >= 18 else "Minor"
print(result)


# 13. Checking character
ch = 'a'

if ch in 'aeiou':
    print("Vowel")
else:
    print("Consonant")


# 14. Checking leap year
year = 2024

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print("Leap year")
else:
    print("Not a leap year")


# 15. Pass statement
num = 10

if num > 0:
    pass
else:
    print("Negative number")
