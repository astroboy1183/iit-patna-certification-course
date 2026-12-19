# 1. String slicing and reverse
text = "machinelearning"
print("First 5 characters:", text[:5])
print("Last 3 characters:", text[-3:])
print("String in reverse:", text[::-1])

# 2. Full name operations
full_name = input("Enter your full name: ")
print("Uppercase:", full_name.upper())

# Extract first name (before first space)
first_space_index = full_name.find(" ")
if first_space_index != -1:
    first_name = full_name[:first_space_index]
else:
    first_name = full_name  # If no space is found
print("First name:", first_name)

# Count 'a' occurrences
print("Number of 'a's:", full_name.lower().count('a'))

# 3. Sentence word split
sentence = input("Enter a sentence: ")
print("Words in sentence:")
for word in sentence.split():
    print(word)

# 4. Replace spaces with dashes
print("With dashes:", sentence.replace(" ", "-"))

# 5. Challenge - Check Python file extension
filename = input("Enter a filename: ")
if filename.endswith(".py"):
    print("Python file detected")
else:
    print("Not a Python file")