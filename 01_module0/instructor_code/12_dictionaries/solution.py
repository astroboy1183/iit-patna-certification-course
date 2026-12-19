# dictionary_tasks_solutions.py
# Solutions for dictionary practice problems

# -------------------------------
# 1. Employee Dictionary
# -------------------------------
employee = {
    "name": "John Doe",
    "id": "E123",
    "position": "Software Engineer",
    "salary": 75000
}

print("1. Employee Details:")
for key, value in employee.items():
    print(f"{key}: {value}")
print("-" * 40)

# -------------------------------
# 2. Store marks and calculate total & average
# -------------------------------
marks = {
    "Math": 85,
    "Science": 92,
    "English": 78
}

total_marks = sum(marks.values())
average_marks = total_marks / len(marks)

marks["Total"] = total_marks
marks["Average"] = average_marks

print("2. Marks Dictionary with Total & Average:")
print(marks)
print("-" * 40)

# -------------------------------
# 3. Contact Book
# -------------------------------
contacts = {
    "Alice": "9876543210",
    "Bob": "9123456780",
    "Charlie": "9988776655"
}

name_to_search = input("Enter a name to search in contacts: ")
phone_number = contacts.get(name_to_search, "Contact not found")

print(f"Phone number for {name_to_search}: {phone_number}")
print("-" * 40)

# -------------------------------
# 4. Character Frequency Counter
# -------------------------------
text = "apple"
char_frequency = {}

for char in text:
    char_frequency[char] = char_frequency.get(char, 0) + 1

print("4. Character Frequency:")
print(char_frequency)
print("-" * 40)

# -------------------------------
# 5. Bonus Challenge - Students with score > 80
# -------------------------------
students = {
    101: {"name": "Rahul", "score": 76},
    102: {"name": "Priya", "score": 88},
    103: {"name": "Amit", "score": 95},
    104: {"name": "Sara", "score": 67}
}

print("5. Students scoring above 80:")
for student_id, info in students.items():
    if info["score"] > 80:
        print(info["name"])
