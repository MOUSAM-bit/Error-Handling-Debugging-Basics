# ============================================================
# Python Error Handling & Debugging - Common Examples
# Task: Demonstrating try-except blocks with common errors
# ============================================================


# -----------------------------------------------
# 1. ZeroDivisionError
# -----------------------------------------------
def divide_numbers(a, b):
    try:
        result = a / b
        print(f"Result: {result}")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero!")
    finally:
        print("Division operation attempted.\n")

print("=== ZeroDivisionError ===")
divide_numbers(10, 2)
divide_numbers(10, 0)


# -----------------------------------------------
# 2. ValueError
# -----------------------------------------------
def convert_to_int(value):
    try:
        number = int(value)
        print(f"Converted successfully: {number}")
    except ValueError:
        print(f"Error: '{value}' cannot be converted to an integer!")
    finally:
        print("Conversion attempted.\n")

print("=== ValueError ===")
convert_to_int("42")
convert_to_int("hello")


# -----------------------------------------------
# 3. FileNotFoundError
# -----------------------------------------------
def read_file(filename):
    try:
        with open(filename, 'r') as f:
            content = f.read()
            print(f"File content: {content}")
    except FileNotFoundError:
        print(f"Error: File '{filename}' was not found!")
    finally:
        print("File read attempted.\n")

print("=== FileNotFoundError ===")
read_file("nonexistent_file.txt")


# -----------------------------------------------
# 4. IndexError
# -----------------------------------------------
def get_item(lst, index):
    try:
        item = lst[index]
        print(f"Item at index {index}: {item}")
    except IndexError:
        print(f"Error: Index {index} is out of range for list of length {len(lst)}!")
    finally:
        print("Index access attempted.\n")

print("=== IndexError ===")
my_list = [10, 20, 30]
get_item(my_list, 1)
get_item(my_list, 10)


# -----------------------------------------------
# 5. KeyError
# -----------------------------------------------
def get_dict_value(dictionary, key):
    try:
        value = dictionary[key]
        print(f"Value for '{key}': {value}")
    except KeyError:
        print(f"Error: Key '{key}' not found in dictionary!")
    finally:
        print("Dictionary access attempted.\n")

print("=== KeyError ===")
student = {"name": "MOUSAM", "age": 20}
get_dict_value(student, "name")
get_dict_value(student, "grade")


# -----------------------------------------------
# 6. TypeError
# -----------------------------------------------
def add_values(a, b):
    try:
        result = a + b
        print(f"Sum: {result}")
    except TypeError:
        print(f"Error: Cannot add {type(a).__name__} and {type(b).__name__}!")
    finally:
        print("Addition attempted.\n")

print("=== TypeError ===")
add_values(5, 3)
add_values("hello", 5)


# -----------------------------------------------
# 7. Multiple except blocks
# -----------------------------------------------
def safe_operation(data, index):
    try:
        number = int(data[index])
        result = 100 / number
        print(f"Result: {result}")
    except IndexError:
        print("Error: Index out of range!")
    except ValueError:
        print("Error: Could not convert to integer!")
    except ZeroDivisionError:
        print("Error: Division by zero!")
    except Exception as e:
        print(f"Unexpected error: {e}")
    finally:
        print("Operation completed.\n")

print("=== Multiple Exceptions ===")
items = ["5", "0", "abc"]
safe_operation(items, 0)   # Works fine
safe_operation(items, 1)   # ZeroDivisionError
safe_operation(items, 2)   # ValueError
safe_operation(items, 99)  # IndexError


# -----------------------------------------------
# 8. Custom Exception
# -----------------------------------------------
class AgeError(Exception):
    """Custom exception for invalid age."""
    pass

def set_age(age):
    try:
        if age < 0 or age > 150:
            raise AgeError(f"Age {age} is not a valid age!")
        print(f"Age set to: {age}")
    except AgeError as e:
        print(f"Custom Error: {e}")
    finally:
        print("Age validation attempted.\n")

print("=== Custom Exception ===")
set_age(25)
set_age(-5)
set_age(200)
