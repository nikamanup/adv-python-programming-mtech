# Experiment 6 - Fibonacci Series: Write a function that returns the Fibonacci series up to a given number.
# Conclusion: The program demonstrates generating a numerical sequence with a function and loop.

def fibonacci(n):
    if n <= 1:
        return n
    elif n == 2:
        return [0,1]
    
    fib_sequence = [0, 1]
    for i in range(2, n):
        next_number = fib_sequence[i - 1] + fib_sequence[i - 2]
        fib_sequence.append(next_number)
    
    return fib_sequence

fib_length = int(input("Enter the length of the Fibonacci sequence: "))
if fib_length <= 0:
    print("Please enter a positive integer.")
else:
    fib_sequence = fibonacci(fib_length)
    print(f"The first {fib_length} numbers in the Fibonacci sequence are: {fib_sequence}")  
"""Experiment 6 - Fibonacci Series: Generate the Fibonacci series up to a requested length."""

