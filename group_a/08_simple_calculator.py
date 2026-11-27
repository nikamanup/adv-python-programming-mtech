# Experiment 8 - Simple Calculator: Perform addition, subtraction, multiplication, or division based on user input.
# Conclusion: The program demonstrates functions, user-selected arithmetic, and division error handling.

def addition(a, b):
    return a + b

def subtraction(a, b):
    return a - b    

def multiplication(a, b):
    return a * b

def division(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b    

print("Simple Calculator")
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
print("Select operation:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")    
choice= input("Enter choice (1/2/3/4): ")
if choice == '1':
    print(f"{num1} + {num2} = {addition(num1, num2)}")
elif choice == '2': 
    print(f"{num1} - {num2} = {subtraction(num1, num2)}")  
elif choice == '3':
    print(f"{num1} * {num2} = {multiplication(num1, num2)}")
elif choice == '4':
    try:
        print(f"{num1} / {num2} = {division(num1, num2)}")
    except ValueError as e:
        print(e)
else:
    print("Invalid input")  
"""Experiment 8 - Simple Calculator: Perform addition, subtraction, multiplication, or division based on user input."""

