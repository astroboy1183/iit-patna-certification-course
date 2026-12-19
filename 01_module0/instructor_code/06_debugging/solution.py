# -----------------------------
# 1. Add and Multiply Two Numbers
# -----------------------------

# Asking user for input
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Performing operations
addition = num1 + num2
multiplication = num1 * num2

print("Addition result:", addition)
print("Multiplication result:", multiplication)

print("-" * 40)

# -----------------------------
# 2. Typecasting Fix
# -----------------------------
# Buggy Version
try:
    result_buggy = "5" + 3   # Will cause TypeError
except TypeError:
    print("❌ Buggy: Cannot add string and integer directly")

# Fixed Version
result_fixed = int("5") + 3
print("✅ Fixed result:", result_fixed)

print("-" * 40)

# -----------------------------
# 3. 100 Years Old Program
# -----------------------------
name = input("Enter your name: ")
age = int(input("Enter your age: "))
current_year = 2025
year_100 = current_year + (100 - age)
print(f"Hi {name}, you will be 100 years old in the year {year_100}")

print("-" * 40)

# -----------------------------
# 4. Buggy Program (and fix)
# -----------------------------

# ❌ Buggy Version
try:
    age_buggy = input("Enter your age: ")  # input returns string
    years_left_buggy = 100 - age_buggy     # This will cause TypeError
    print("Years left to turn 100:", years_left_buggy)
except TypeError:
    print("❌ Buggy: Cannot subtract string from integer")

# ✅ Fixed Version
age_fixed = int(input("Enter your age: "))
years_left_fixed = 100 - age_fixed
print("✅ Years left to turn 100:", years_left_fixed)