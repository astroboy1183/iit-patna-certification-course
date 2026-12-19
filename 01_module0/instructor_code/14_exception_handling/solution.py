# 1. File reading with try-except-finally
def read_file_content(filename):
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print("File content:\n", content)
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")
    finally:
        print("File read attempt complete.\n")


# 2. Positive number validation
def get_positive_number():
    try:
        num = int(input("Enter a positive number: "))
        if num <= 0:
            raise ValueError("Number must be positive and non-zero.")
        print(f"You entered: {num}")
    except ValueError as e:
        print("Invalid input:", e)
    finally:
        print("Number check complete.\n")


# 3. Custom exception: OutOfRangeError
class OutOfRangeError(Exception):
    pass

def check_number_in_range(num):
    try:
        if not (1 <= num <= 100):
            raise OutOfRangeError(f"{num} is not between 1 and 100.")
        print(f"{num} is within range.")
    except OutOfRangeError as e:
        print("Range error:", e)
    finally:
        print("Range check complete.\n")


# 4. Division with ZeroDivisionError and ValueError handling
def safe_division():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        result = a / b
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except ValueError:
        print("Error: Please enter valid numbers.")
    else:
        print(f"Result: {result}")
    finally:
        print("Done.\n")


# 5. Password validation with custom exception
class WeakPasswordError(Exception):
    pass

def validate_password(password):
    try:
        if len(password) < 6:
            raise WeakPasswordError("Password must be at least 6 characters long.")
        if not any(char.isdigit() for char in password):
            raise WeakPasswordError("Password must contain at least one digit.")
        print("Password is valid.")
    except WeakPasswordError as e:
        print("Weak password:", e)
    finally:
        print("Password validation complete.\n")


# ------------------ Run for testing ------------------
if __name__ == "__main__":
    # 1
    read_file_content("sample.txt")

    # 2
    get_positive_number()

    # 3
    try:
        num = int(input("Enter a number between 1 and 100: "))
        check_number_in_range(num)
    except ValueError:
        print("Invalid input: Please enter an integer.\n")

    # 4
    safe_division()

    # 5
    pwd = input("Enter a password: ")
    validate_password(pwd)
