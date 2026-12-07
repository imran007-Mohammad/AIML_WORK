
# 1. Basic recursion
def greet(n):
    if n == 0:
        return
    print("Hello")
    greet(n - 1)

greet(3)


# 2. Print numbers from 1 to N
def print_ascending(n):
    if n == 0:
        return
    print_ascending(n - 1)
    print(n)

print_ascending(5)


# 3. Print numbers from N to 1
def print_descending(n):
    if n == 0:
        return
    print(n)
    print_descending(n - 1)

print_descending(5)


# 4. Sum of first N natural numbers
def natural_sum(n):
    if n == 0:
        return 0
    return n + natural_sum(n - 1)

print(natural_sum(5))


# 5. Factorial of a number
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))


# 6. Fibonacci series (Nth term)
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

for i in range(7):
    print(fibonacci(i), end=" ")


# 7. Power of a number
def power(a, b):
    if b == 0:
        return 1
    return a * power(a, b - 1)

print(power(2, 3))


# 8. Sum of digits
def digit_sum(n):
    if n == 0:
        return 0
    return n % 10 + digit_sum(n // 10)

print(digit_sum(1234))


# 9. Count digits
def count_digits(n):
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)

print(count_digits(12345))


# 10. Reverse a string
def reverse_string(s):
    if len(s) == 0:
        return s
    return reverse_string(s[1:]) + s[0]

print(reverse_string("Python"))


# 11. Check palindrome
def palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return palindrome(s[1:-1])

print(palindrome("madam"))


# 12. Greatest Common Divisor (GCD)
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

print(gcd(12, 18))


# 13. Product of list elements
def product(numbers, n):
    if n == 0:
        return 1
    return numbers[n - 1] * product(numbers, n - 1)

arr = [2, 3, 4]
print(product(arr, len(arr)))


# 14. Find maximum in a list
def maximum(arr, n):
    if n == 1:
        return arr[0]
    return max(arr[n - 1], maximum(arr, n - 1))

arr = [10, 40, 20, 50, 30]
print(maximum(arr, len(arr)))


# 15. Check whether a number is prime
def is_prime(n, divisor=2):
    if n < 2:
        return False
    if divisor * divisor > n:
        return True
    if n % divisor == 0:
        return False
    return is_prime(n, divisor + 1)

print(is_prime(17))


# 16. Binary search using recursion
def binary_search(arr, low, high, target):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search(arr, low, mid - 1, target)
    else:
        return binary_search(arr, mid + 1, high, target)

arr = [10, 20, 30, 40, 50]
print(binary_search(arr, 0, len(arr) - 1, 30))


# 17. Tower of Hanoi
def hanoi(n, source, auxiliary, destination):
    if n == 1:
        print(source, "->", destination)
        return

    hanoi(n - 1, source, destination, auxiliary)
    print(source, "->", destination)
    hanoi(n - 1, auxiliary, source, destination)

hanoi(3, 'A', 'B', 'C')
