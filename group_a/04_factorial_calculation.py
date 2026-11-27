# Experiment 4 - Factorial Calculation: Write a program that calculates the factorial of a given number using a loop.
# Conclusion: The program demonstrates calculating a factorial through repeated multiplication in a loop.

factorial_number = int(input("Enter a number to calculate its factorial: "))
if factorial_number < 0:
    print("Factorial is not defined for negative numbers.")
else:
    result = 1
    for number in range(2, factorial_number + 1):
        result *= number
    print(f"The factorial of {factorial_number} is {result}.")    
"""Experiment 4 - Factorial Calculation: Calculate the factorial of a given number using a function."""

