# tuple_tasks.py

# 1. Create a tuple of 5 numbers and print first, last, and middle 3 elements
numbers = (10, 20, 30, 40, 50)
print("First element:", numbers[0])
print("Last element:", numbers[-1])
print("Middle 3 elements:", numbers[1:4])

print("-" * 40)

# 2. Tuple of fruits: count and index
fruits = ("apple", "banana", "cherry", "apple", "mango", "apple")
print("Count of 'apple':", fruits.count("apple"))
print("Index of 'banana':", fruits.index("banana"))

print("-" * 40)

# 3. Unpack a student tuple
student = ("Alex", 23, "B.Tech")
name, age, course = student
print(f"Name: {name} | Age: {age} | Course: {course}")

print("-" * 40)

# 4. User input: 3 favorite movies
movies = (
    input("Enter first favorite movie: "),
    input("Enter second favorite movie: "),
    input("Enter third favorite movie: ")
)
print("Your favorite movies are:", movies)

print("-" * 40)

# 5. Challenge: Loop through tuple and print only even numbers
nums = (12, 7, 4, 19, 28, 33, 40)
print("Even numbers from tuple:")
for num in nums:
    if num % 2 == 0:
        print(num)
