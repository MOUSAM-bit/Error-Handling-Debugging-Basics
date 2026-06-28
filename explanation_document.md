# Python Error Handling & Debugging — Explanation Document

## What is Error Handling?

Error handling in Python allows programs to **gracefully respond** to unexpected situations instead of crashing. The primary mechanism is the `try-except` block.

---

## try-except Block Structure

```python
try:
    # Code that might raise an error
except ErrorType:
    # What to do if that error occurs
else:
    # Runs only if NO exception occurred
finally:
    # Always runs, error or not
```

---

## Common Errors Handled in This Project

| Error Type         | When It Occurs                                      | Example                        |
|--------------------|-----------------------------------------------------|--------------------------------|
| `ZeroDivisionError`| Dividing a number by zero                           | `10 / 0`                       |
| `ValueError`       | Wrong value type for an operation                   | `int("hello")`                 |
| `FileNotFoundError`| Trying to open a file that doesn't exist            | `open("missing.txt")`          |
| `IndexError`       | Accessing a list index that doesn't exist           | `lst[99]` on a 3-item list     |
| `KeyError`         | Accessing a dictionary key that doesn't exist       | `dict["missing_key"]`          |
| `TypeError`        | Performing an operation on incompatible types       | `"hello" + 5`                  |

---

## Key Concepts Used

### 1. Single Exception
```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")
```

### 2. Multiple Exceptions
```python
try:
    ...
except ValueError:
    print("Value error!")
except IndexError:
    print("Index error!")
```

### 3. The `finally` Block
Runs whether or not an error occurred — great for cleanup tasks like closing files.

```python
try:
    f = open("file.txt")
except FileNotFoundError:
    print("File not found!")
finally:
    print("This always runs.")
```

### 4. Custom Exceptions
You can define your own exception classes for domain-specific errors:

```python
class AgeError(Exception):
    pass

raise AgeError("Age must be between 0 and 150")
```

---

## Output Summary

The program `error_handling_examples.py` demonstrates:
-  Successful operations (no exception path)
- Handled exceptions (except path with friendly messages)
- `finally` blocks always executing
-  Multiple except blocks for different errors
-  A custom exception class (`AgeError`)

---

