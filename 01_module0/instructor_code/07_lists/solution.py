# list_tasks_solutions.py
# Solutions to list-based exercises

# -------------------------------
# 1. Cities list operations
# -------------------------------
cities = ["New York", "London", "Paris", "Tokyo", "Sydney"]

# Add a new city at the end
cities.append("Berlin")

# Insert one at the 2nd position (index 1)
cities.insert(1, "Toronto")

# Remove the last city and print it
removed_city = cities.pop()  # pop() removes and returns the last item
print("Removed city:", removed_city)

print("Final cities list:", cities)
print("-" * 40)

# -------------------------------
# 2. Number list operations
# -------------------------------
numbers = [3, 1, 4, 1, 5, 9]

# Count how many times 1 appears
count_ones = numbers.count(1)
print("Number of times 1 appears:", count_ones)

# Sort the list in ascending order
numbers.sort()
print("Sorted list:", numbers)

# Reverse the list
numbers.reverse()
print("Reversed list:", numbers)
print("-" * 40)

# -------------------------------
# 3. Favorite foods from user input
# -------------------------------
favorite_foods = []

print("Enter your 3 favorite foods:")
for i in range(3):
    food = input(f"Food {i+1}: ")
    favorite_foods.append(food)

print("Your favorite foods are:", favorite_foods)
print("-" * 40)

# -------------------------------
# 4. Student names operations
# -------------------------------
students = ["Alice", "Bob", "Charlie", "David"]

# Print the list in reverse using slicing
print("Students in reverse order:", students[::-1])

# Check if "John" is in the list
if "John" in students:
    print("John is in the list.")
else:
    print("John is not in the list.")
print("-" * 40)

# -------------------------------
# 5. Challenge
# -------------------------------

# Create a list of even numbers from 2 to 20
# Using a loop
even_numbers = []
for num in range(2, 21, 2):
    even_numbers.append(num)

print("Even numbers from 2 to 20:", even_numbers)

# Store multiple student records in a nested list
# Format: [name, score]
student_records = [
    ["Alice", 90],
    ["Bob", 85],
    ["Charlie", 92]
]

print("Student records:")
for record in student_records:
    print(f"Name: {record[0]}, Score: {record[1]}")
