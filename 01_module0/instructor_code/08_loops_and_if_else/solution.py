# task_solutions_2.py

# 1. Check if a number is even or odd
num = int(input("Enter a number: "))
if num % 2 == 0:
    print(f"{num} is even.")
else:
    print(f"{num} is odd.")

print("-" * 40)

# 2. Loop through numbers 1 to 10 and print only even numbers using continue
print("Even numbers between 1 and 10:")
for i in range(1, 11):
    if i % 2 != 0:
        continue
    print(i)

print("-" * 40)

# 3. Number guessing game between 1–5
secret_number = 3
while True:
    guess = int(input("Guess a number between 1 and 5: "))
    if guess == secret_number:
        print("You guessed it right!")
        break
    else:
        print("Wrong guess, try again.")

print("-" * 40)

# 4. Sum of numbers from 1 to 100
total_sum = 0
for i in range(1, 101):
    total_sum += i
print("Sum of numbers from 1 to 100 is:", total_sum)

print("-" * 40)

# 5. Count vowels in a string
text = input("Enter a string: ").lower()
vowels = "aeiou"
vowel_count = 0
for char in text:
    if char in vowels:
        vowel_count += 1
print("Number of vowels:", vowel_count)

print("-" * 40)

# 6. BONUS: Simple login system with 3 attempts
username = "admin"
password = "1234"
attempts = 3

while attempts > 0:
    user_input = input("Enter username: ")
    pass_input = input("Enter password: ")
    if user_input == username and pass_input == password:
        print("Login successful!")
        break
    else:
        attempts -= 1
        print(f"Incorrect credentials. {attempts} attempts left.")

if attempts == 0:
    print("Account locked.")
