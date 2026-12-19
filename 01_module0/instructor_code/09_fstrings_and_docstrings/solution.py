# 1. Create a function area_of_circle(radius) that returns the area using π ≈ 3.14 and includes a docstring.
def area_of_circle(radius):
    """
    Calculate the area of a circle given its radius.
    Formula: Area = π * r^2
    π is approximated as 3.14
    """
    return 3.14 * radius * radius


# 2. Use an f-string to print:
# Name: Alice, Age: 25, Score: 89.5%
name = "Alice"
age = 25
score = 89.5
print(f"Name: {name}, Age: {age}, Score: {score}%")


# 3. Using an f-string, take two numbers from the user and print:
# Sum of <a> and <b> is <sum>
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
print(f"Sum of {a} and {b} is {a + b}")


# 4. Write a function is_even(num) that returns True if number is even.
def is_even(num):
    """
    Check if a number is even.
    Logic: A number is even if it is divisible by 2 (num % 2 == 0).
    """
    return num % 2 == 0


# Test the is_even function
print(is_even(4))   # True
print(is_even(7))   # False


# 5. Challenge: Take name and marks as input and print a report card using f-string.
student_name = input("Enter student's name: ")
marks = float(input("Enter marks: "))

# Simple grading logic
if marks >= 90:
    grade = "A+"
elif marks >= 80:
    grade = "A"
elif marks >= 70:
    grade = "B+"
elif marks >= 60:
    grade = "B"
else:
    grade = "C"

print("\nStudent Report:")
print("---------------")
print(f"Name: {student_name}")
print(f"Marks: {marks}%")
print(f"Grade: {grade}")
