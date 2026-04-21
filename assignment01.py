"""
BASIC PYTHON CONCEPTS - ASSIGNMENT 01
=====================================
Topics: Variables, Data Types, Operators, Conditions
"""

# ============================================================================
# 1. VARIABLES AND DATA TYPES
# ============================================================================

print("=" * 60)
print("1. VARIABLES AND DATA TYPES")
print("=" * 60)

# Integer
age = 25
print(f"Age (int): {age}, Type: {type(age)}")

# Float
height = 5.9
print(f"Height (float): {height}, Type: {type(height)}")

# String
name = "Alice"
print(f"Name (str): {name}, Type: {type(name)}")

# Boolean
is_student = True
print(f"Is Student (bool): {is_student}, Type: {type(is_student)}")

# List
grades = [85, 90, 78, 92]
print(f"Grades (list): {grades}, Type: {type(grades)}")

# Tuple
coordinates = (10, 20)
print(f"Coordinates (tuple): {coordinates}, Type: {type(coordinates)}")

# Dictionary
student_info = {"name": "Alice", "age": 25, "grade": "A"}
print(f"Student Info (dict): {student_info}, Type: {type(student_info)}")

# Set
unique_numbers = {1, 2, 3, 4, 5}
print(f"Unique Numbers (set): {unique_numbers}, Type: {type(unique_numbers)}")


# ============================================================================
# 2. OPERATORS
# ============================================================================

print("\n" + "=" * 60)
print("2. OPERATORS")
print("=" * 60)

# Arithmetic Operators
a = 15
b = 4

print("\nArithmetic Operators:")
print(f"Addition: {a} + {b} = {a + b}")
print(f"Subtraction: {a} - {b} = {a - b}")
print(f"Multiplication: {a} * {b} = {a * b}")
print(f"Division: {a} / {b} = {a / b}")
print(f"Floor Division: {a} // {b} = {a // b}")
print(f"Modulus: {a} % {b} = {a % b}")
print(f"Exponentiation: {a} ** {b} = {a ** b}")

# Comparison Operators
print("\nComparison Operators:")
print(f"{a} == {b}: {a == b}")
print(f"{a} != {b}: {a != b}")
print(f"{a} > {b}: {a > b}")
print(f"{a} < {b}: {a < b}")
print(f"{a} >= {b}: {a >= b}")
print(f"{a} <= {b}: {a <= b}")

# Logical Operators
print("\nLogical Operators:")
x = True
y = False
print(f"{x} and {y}: {x and y}")
print(f"{x} or {y}: {x or y}")
print(f"not {x}: {not x}")

# Assignment Operators
print("\nAssignment Operators:")
num = 10
print(f"Initial value: {num}")
num += 5
print(f"After += 5: {num}")
num -= 3
print(f"After -= 3: {num}")
num *= 2
print(f"After *= 2: {num}")
num /= 4
print(f"After /= 4: {num}")


# ============================================================================
# 3. CONDITIONS (IF, ELIF, ELSE)
# ============================================================================

print("\n" + "=" * 60)
print("3. CONDITIONS")
print("=" * 60)

# Simple if statement
score = 85
print(f"\nScore: {score}")
if score >= 80:
    print("Grade: A (Excellent)")

# if-else statement
age = 17
print(f"\nAge: {age}")
if age >= 18:
    print("You are an adult")
else:
    print("You are a minor")

# if-elif-else statement
marks = 72
print(f"\nMarks: {marks}")
if marks >= 90:
    print("Grade: A (Outstanding)")
elif marks >= 80:
    print("Grade: B (Very Good)")
elif marks >= 70:
    print("Grade: C (Good)")
elif marks >= 60:
    print("Grade: D (Satisfactory)")
else:
    print("Grade: F (Fail)")

# Multiple conditions using and, or
student_age = 20
has_license = True
print(f"\nAge: {student_age}, Has License: {has_license}")
if student_age >= 18 and has_license:
    print("Eligible to drive")
else:
    print("Not eligible to drive")

# Nested conditions
number = 15
print(f"\nNumber: {number}")
if number > 0:
    if number % 2 == 0:
        print("Positive even number")
    else:
        print("Positive odd number")
else:
    if number == 0:
        print("Zero")
    else:
        print("Negative number")

# Ternary Operator (Conditional Expression)
age = 25
status = "Adult" if age >= 18 else "Minor"
print(f"\nTernary Operator: Age {age} -> {status}")

# Checking string conditions
name = "Bob"
print(f"\nName: {name}")
if name == "Alice":
    print("Hello Alice!")
elif name == "Bob":
    print("Hello Bob!")
else:
    print("Hello stranger!")

# Checking if value is in a list
fruits = ["apple", "banana", "orange"]
fruit = "banana"
print(f"\nFruit list: {fruits}")
if fruit in fruits:
    print(f"{fruit} is in the list")
else:
    print(f"{fruit} is not in the list")

# Checking membership
if "apple" in fruits:
    print("Apple is available")

# Checking range
value = 50
print(f"\nValue: {value}")
if 0 <= value <= 100:
    print("Value is between 0 and 100")


# ============================================================================
# 4. PRACTICAL EXAMPLES
# ============================================================================

print("\n" + "=" * 60)
print("4. PRACTICAL EXAMPLES")
print("=" * 60)

# Example 1: Calculator with conditions
print("\nExample 1: Simple Calculator")
num1 = 10
num2 = 5
operator = "+"

if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    result = num1 / num2 if num2 != 0 else "Error: Division by zero"
else:
    result = "Invalid operator"

print(f"{num1} {operator} {num2} = {result}")

# Example 2: Checking if a number is prime
print("\nExample 2: Check if number is prime")
num = 17
is_prime = True

if num < 2:
    is_prime = False
else:
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            is_prime = False
            break

print(f"Is {num} prime? {is_prime}")

# Example 3: Grade calculation with conditions
print("\nExample 3: Student Grade Report")
student_name = "Charlie"
subject_marks = [85, 90, 78, 92, 88]
average = sum(subject_marks) / len(subject_marks)

print(f"Student: {student_name}")
print(f"Marks: {subject_marks}")
print(f"Average: {average:.2f}")

if average >= 90:
    grade = "A+"
elif average >= 80:
    grade = "A"
elif average >= 70:
    grade = "B"
elif average >= 60:
    grade = "C"
else:
    grade = "F"

print(f"Grade: {grade}")

# Example 4: Type checking
print("\nExample 4: Type Checking")
data = 42
if isinstance(data, int):
    print(f"{data} is an integer")
elif isinstance(data, float):
    print(f"{data} is a float")
elif isinstance(data, str):
    print(f"{data} is a string")

print("\n" + "=" * 60)
print("END OF ASSIGNMENT 01")
print("=" * 60)
