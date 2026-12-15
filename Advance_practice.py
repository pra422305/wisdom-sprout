
# ==========================================
# 1. DATA TYPES
# ==========================================

# 1. Find data type of every value in mixed list
data = [10, 10.5, "Python", True, 5+2j]
for item in data:
    print(item, type(item))


# 2. Convert nested list into tuple of tuples
data = [[1, 2], [3, 4], [5, 6]]
result = tuple(tuple(x) for x in data)
print(result)


# 3. Remove duplicates while preserving order
data = [1, 2, 3, 2, "Python", 1, "Java"]
result = []
for item in data:
    if item not in result:
        result.append(item)
print(result)


# ==========================================
# 2. OPERATORS
# ==========================================

# 4. Check whether number is power of 2
n = int(input("Enter number: "))
if n > 0 and (n & (n - 1)) == 0:
    print("Power of 2")
else:
    print("Not a power of 2")


# 5. Swap two numbers using XOR
a = 10
b = 20
a = a ^ b
b = a ^ b
a = a ^ b
print("a =", a, "b =", b)


# 6. Divisible by both 4 and 6
n = int(input("Enter number: "))
if n % 4 == 0 and n % 6 == 0:
    print("Divisible by both")
else:
    print("Not divisible by both")


# 7. Electricity bill calculation
units = int(input("Enter units: "))
if units <= 100:
    bill = units * 2
elif units <= 200:
    bill = 100 * 2 + (units - 100) * 3
else:
    bill = 100 * 2 + 100 * 3 + (units - 200) * 5
print("Electricity Bill:", bill)


# ==========================================
# 3. CONDITIONAL STATEMENTS
# ==========================================

# 8. Check whether three sides form a triangle
a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if a > 0 and b > 0 and c > 0 and a+b > c and a+c > b and b+c > a:
    print("Valid Triangle")
else:
    print("Invalid Triangle")


# 9. Find type of triangle
a = int(input("Enter first side: "))
b = int(input("Enter second side: "))
c = int(input("Enter third side: "))

if a <= 0 or b <= 0 or c <= 0 or a+b <= c or a+c <= b or b+c <= a:
    print("Invalid Triangle")
elif a == b == c:
    print("Equilateral")
elif a == b or b == c or a == c:
    print("Isosceles")
else:
    print("Scalene")


# 10. Simple ATM menu
balance = 5000

while True:
    print("\n1. Withdraw")
    print("2. Deposit")
    print("3. Balance")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        amount = int(input("Enter amount: "))
        if 0 < amount <= balance:
            balance -= amount
            print("Withdrawal successful")
        else:
            print("Invalid amount or insufficient balance")

    elif choice == 2:
        amount = int(input("Enter amount: "))
        if amount > 0:
            balance += amount
            print("Deposit successful")
        else:
            print("Invalid amount")

    elif choice == 3:
        print("Balance:", balance)

    elif choice == 4:
        print("Thank you!")
        break

    else:
        print("Invalid choice")


# 11. Income tax calculation (illustrative slabs)
income = float(input("Enter annual income: "))

if income <= 300000:
    tax = 0
elif income <= 600000:
    tax = (income - 300000) * 0.05
elif income <= 900000:
    tax = 15000 + (income - 600000) * 0.10
else:
    tax = 45000 + (income - 900000) * 0.15

print("Income Tax:", tax)


# 12. Menu-driven calculator
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

choice = int(input("Enter choice: "))

if choice == 1:
    print("Result:", a + b)
elif choice == 2:
    print("Result:", a - b)
elif choice == 3:
    print("Result:", a * b)
elif choice == 4:
    if b != 0:
        print("Result:", a / b)
    else:
        print("Cannot divide by zero")
else:
    print("Invalid choice")


# ==========================================
# 4. LOOPS
# ==========================================

# 13. Print prime numbers between 1 and n
n = int(input("Enter n: "))

for num in range(2, n + 1):
    count = 0
    for i in range(1, num + 1):
        if num % i == 0:
            count += 1
    if count == 2:
        print(num, end=" ")


# 14. Factorial using loop
n = int(input("\nEnter number: "))
fact = 1

for i in range(1, n + 1):
    fact *= i

print("Factorial:", fact)


# 15. Fibonacci series
n = int(input("Enter number of terms: "))
a, b = 0, 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b


# 16. Armstrong number
n = int(input("\nEnter number: "))

temp = n
power = len(str(n))
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** power
    temp //= 10

if total == n:
    print("Armstrong Number")
else:
    print("Not Armstrong")


# 17. Reverse number and check palindrome
n = int(input("Enter number: "))
temp = n
reverse = 0

while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10

print("Reverse:", reverse)

if n == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")


# 18. GCD of two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

while b != 0:
    a, b = b, a % b

print("GCD:", abs(a))


# ==========================================
# 5. FUNCTIONS
# ==========================================

# 19. Check string palindrome
def palindrome(s):
    if s == s[::-1]:
        print("Palindrome")
    else:
        print("Not Palindrome")

palindrome("madam")


# 20. Count vowels and consonants
def count_letters(s):
    vowels = 0
    consonants = 0

    for ch in s.lower():
        if ch.isalpha():
            if ch in "aeiou":
                vowels += 1
            else:
                consonants += 1

    print("Vowels:", vowels)
    print("Consonants:", consonants)

count_letters("Python Programming")


# 21. Simple and compound interest
def interest(p, r, t):
    si = (p * r * t) / 100
    ci = p * (1 + r / 100) ** t - p

    print("Simple Interest:", si)
    print("Compound Interest:", ci)

interest(10000, 5, 2)


# 22. Return all factors
def factors(n):
    result = []

    for i in range(1, abs(n) + 1):
        if n % i == 0:
            result.append(i)

    return result

print(factors(12))


# 23. Find second-largest number
def second_largest(lst):
    unique = sorted(set(lst))

    if len(unique) < 2:
        return "Second largest does not exist"

    return unique[-2]

print(second_largest([10, 20, 30, 40, 30]))


# ==========================================
# 6. LISTS
# ==========================================

# 24. Merge two lists without duplicates
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]

result = []
for x in a + b:
    if x not in result:
        result.append(x)

print(result)


# 25. Second-largest and second-smallest
lst = [10, 20, 30, 40, 50]
unique = sorted(set(lst))

if len(unique) >= 2:
    print("Second Smallest:", unique[1])
    print("Second Largest:", unique[-2])
else:
    print("Not enough unique elements")


# 26. Rotate list left by k positions
lst = [1, 2, 3, 4, 5]
k = 2

k = k % len(lst)
result = lst[k:] + lst[:k]

print(result)


# 27. Separate even and odd numbers
lst = [1, 2, 3, 4, 5, 6]
even = []
odd = []

for x in lst:
    if x % 2 == 0:
        even.append(x)
    else:
        odd.append(x)

print("Even:", even)
print("Odd:", odd)


# 28. Find common elements
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]

common = []

for x in a:
    if x in b and x not in common:
        common.append(x)

print(common)


# ==========================================
# 7. TUPLES AND SETS
# ==========================================

# 29. Frequency of each tuple element
t = (1, 2, 2, 3, 3, 3, 4)
frequency = {}

for x in t:
    frequency[x] = frequency.get(x, 0) + 1

print(frequency)


# 30. Union, intersection and difference
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("Union:", a | b)
print("Intersection:", a & b)
print("Difference:", a - b)


# 31. Check subset
a = {1, 2}
b = {1, 2, 3, 4}

if a.issubset(b):
    print("A is subset of B")
else:
    print("A is not subset of B")


# ==========================================
# 8. DICTIONARIES
# ==========================================

# 32. Count word frequency
sentence = "python is easy and python is powerful"
words = sentence.split()
frequency = {}

for word in words:
    frequency[word] = frequency.get(word, 0) + 1

print(frequency)


# 33. Create dictionary from two lists
keys = ["name", "age", "city"]
values = ["Pratiksha", 21, "Nashik"]

result = dict(zip(keys, values))
print(result)


# 34. Sort dictionary by values
data = {"A": 30, "B": 10, "C": 20}

result = dict(sorted(data.items(), key=lambda x: x[1]))
print(result)


# ==========================================
# 9. FILE HANDLING
# ==========================================

# 35. Count lines, words and characters
with open("sample.txt", "r") as file:
    content = file.read()

lines = content.splitlines()
words = content.split()
characters = len(content)

print("Lines:", len(lines))
print("Words:", len(words))
print("Characters:", characters)


# 36. Copy even-numbered lines into another file
with open("input.txt", "r") as source:
    lines = source.readlines()

with open("output.txt", "w") as destination:
    for i, line in enumerate(lines, start=1):
        if i % 2 == 0:
            destination.write(line)

print("Even lines copied successfully")


# ==========================================
# 10. EXCEPTION HANDLING
# ==========================================

# 37. Handle invalid integer input
try:
    n = int(input("Enter an integer: "))
    print("Number:", n)
except ValueError:
    print("Invalid input! Enter an integer.")


# 38. Handle file not found error
try:
    with open("sample.txt", "r") as file:
        content = file.read()
        print(content)
except FileNotFoundError:
    print("File not found!")


# ==========================================
# 11. MODULES
# ==========================================

# 39. Random password generator
import random
import string

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(length):
    password += random.choice(characters)

print("Random Password:", password)


# 40. Calculate days between two dates
from datetime import datetime

date1 = input("Enter first date (DD-MM-YYYY): ")
date2 = input("Enter second date (DD-MM-YYYY): ")

d1 = datetime.strptime(date1, "%d-%m-%Y")
d2 = datetime.strptime(date2, "%d-%m-%Y")

difference = abs((d2 - d1).days)

print("Difference in days:", difference)
