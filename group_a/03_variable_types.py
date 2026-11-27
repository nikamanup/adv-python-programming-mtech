# Experiment 3 - Variable Types and Operations: Declare integer, float, string, and boolean variables, perform operations, and print the results.
# Conclusion: The program demonstrates common Python data types, operators, comparisons, and conversions.

# Variable types and operations

# Integers
age = 25
# Floats
price = 49.99
# Strings
name = "Anup"
message = 'Hello, ' + name
# Booleans
is_student = True
# None
address = None
# Arithmetic operations
result = age + 5
product = age * 2
quotient = age / 2
remainder = age % 2
# Comparison operations
is_adult = age >= 18
is_younger_than_30 = age < 30
# Type conversion
age_as_string = str(age)
price_as_integer = int(price)
# Print values and their types
def print_value(label, value):
    print(f"{label:<24} Value: {str(value):<20} Type: {type(value).__name__}")

print("Values and their types")
print("-" * 70)
print_value("Age", age)
print_value("Price", price)
print_value("Name", name)
print_value("Message", message)
print_value("Is student", is_student)
print_value("Address", address)
print_value("Age as string", age_as_string)
print_value("Price as integer", price_as_integer)

print("\nArithmetic results")
print("-" * 70)
print_value("Age + 5", result)
print_value("Age * 2", product)
print_value("Age / 2", quotient)
print_value("Age % 2", remainder)

print("\nComparison results")
print("-" * 70)
print_value("Age >= 18", is_adult)
print_value("Age < 30", is_younger_than_30)
"""Experiment 3 - Variable Types and Operations: Declare integer, float, string, and boolean variables and perform operations."""

