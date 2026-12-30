import random

# 1. Even or Odd Function
def is_even(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"


# 2. Largest of Two Numbers
def largest(a, b):
    if a > b:
        return a
    else:
        return b


# 3. Print Numbers
def print_numbers(n):
    for i in range(1, n + 1):
        print(i)


# 4. Sum of Numbers
def sum_n(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


# 5. Multiplication Table
def table(n):
    for i in range(1, 11):
        print(n, "x", i, "=", n * i)


# 6. Count Even Numbers
def count_even(numbers):
    count = 0
    for num in numbers:
        if num % 2 == 0:
            count += 1
    return count


# 7. Find Maximum Without Using max()
def find_max(numbers):
    if not numbers:
        return None

    maximum = numbers[0]

    for num in numbers:
        if num > maximum:
            maximum = num

    return maximum


# 8. FizzBuzz
def fizzbuzz():
    for i in range(1, 101):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
        else:
            print(i)


# 9. Palindrome Checker
def palindrome(s):
    s = s.lower()
    if s == s[::-1]:
        return True
    else:
        return False


# 10. Count Vowels
def count_vowels(s):
    count = 0
    vowels = "aeiou"

    for char in s.lower():
        if char in vowels:
            count += 1

    return count


# 11. Second Largest Number Without Using sort()
def second_largest(numbers):
    if len(numbers) < 2:
        return None

    largest_num = None
    second = None

    for num in numbers:
        if largest_num is None or num > largest_num:
            second = largest_num
            largest_num = num
        elif num != largest_num and (second is None or num > second):
            second = num

    return second


# 12. Guessing Game
def guessing_game():
    secret_number = random.randint(1, 10)

    while True:
        guess = int(input("Guess a number between 1 and 10: "))

        if guess == secret_number:
            print("Correct! You guessed it.")
            break
        elif guess < secret_number:
            print("Too low! Try again.")
        else:
            print("Too high! Try again.")


# 13. Grade Calculator
def grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80:
        return "B"
    elif marks >= 70:
        return "C"
    elif marks >= 60:
        return "D"
    else:
        return "F"


# Testing All Functions
print("1. Even or Odd:", is_even(10))

print("2. Largest:", largest(20, 15))

print("3. Numbers:")
print_numbers(5)

print("4. Sum:", sum_n(10))

print("5. Multiplication Table:")
table(5)

print("6. Count Even:", count_even([1, 2, 3, 4, 6]))

print("7. Maximum:", find_max([10, 25, 5, 40, 15]))

print("8. FizzBuzz:")
fizzbuzz()

print("9. Palindrome:", palindrome("madam"))

print("10. Vowels:", count_vowels("Hello World"))

print("11. Second Largest:", second_largest([10, 20, 40, 30, 40]))

print("12. Guessing Game:")
guessing_game()

print("13. Grade:", grade(85))
