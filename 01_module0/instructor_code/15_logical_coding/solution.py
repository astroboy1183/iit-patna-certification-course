# 1. Even-Odd Counter
def even_odd_counter():
    numbers = [int(input(f"Enter number {i+1}: ")) for i in range(10)]
    even_count = sum(1 for num in numbers if num % 2 == 0)
    odd_count = len(numbers) - even_count
    print(f"Even numbers: {even_count}")
    print(f"Odd numbers: {odd_count}")

# 2. Count Vowels in a String
def count_vowels():
    text = input("Enter a string: ").lower()
    vowels = "aeiou"
    count = sum(1 for char in text if char in vowels)
    print(f"Number of vowels: {count}")

# 3. Fibonacci Sequence (first 10 numbers)
def fibonacci_sequence():
    a, b = 0, 1
    for _ in range(10):
        print(a, end=" ")
        a, b = b, a + b
    print()

# 4. Reverse an Integer
def reverse_integer():
    num = int(input("Enter an integer: "))
    reversed_num = int(str(num)[::-1])
    print(f"Reversed number: {reversed_num}")

# 5. Sum of Digits
def sum_of_digits():
    num = int(input("Enter a number: "))
    digit_sum = sum(int(d) for d in str(num))
    print(f"Sum of digits: {digit_sum}")

# 6. Multiplication Table Generator
def multiplication_table():
    num = int(input("Enter a number for the table: "))
    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")

# 7. Find All Divisors of a Number
def find_divisors():
    num = int(input("Enter a number: "))
    divisors = [i for i in range(1, num + 1) if num % i == 0]
    print(f"Divisors: {', '.join(map(str, divisors))}")

# 8. Count Words in a Sentence
def count_words():
    sentence = input("Enter a sentence: ").strip()
    words = sentence.split()
    print(f"Number of words: {len(words)}")

# -------------------------------
# Main Menu to Test Functions
# -------------------------------
if __name__ == "__main__":
    print("\nChoose a task to run:")
    print("1. Even-Odd Counter")
    print("2. Count Vowels")
    print("3. Fibonacci Sequence")
    print("4. Reverse an Integer")
    print("5. Sum of Digits")
    print("6. Multiplication Table")
    print("7. Find Divisors")
    print("8. Count Words")
    
    choice = int(input("Enter your choice (1-8): "))

    if choice == 1:
        even_odd_counter()
    elif choice == 2:
        count_vowels()
    elif choice == 3:
        fibonacci_sequence()
    elif choice == 4:
        reverse_integer()
    elif choice == 5:
        sum_of_digits()
    elif choice == 6:
        multiplication_table()
    elif choice == 7:
        find_divisors()
    elif choice == 8:
        count_words()
    else:
        print("Invalid choice!")
