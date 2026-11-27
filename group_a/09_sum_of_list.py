# Experiment 9 - Sum of List: Sum all the numbers in a list using a while loop.
# Conclusion: The program demonstrates traversing a list and accumulating its values with a while loop.

def sum_of_list(numbers):
    total = 0
    index = 0
    while index < len(numbers):
        total += numbers[index]
        index += 1
    return total


# Example usage
numbers = [1, 2, 3, 4, 5]
result = sum_of_list(numbers)
print(f"The sum of the list {numbers} is: {result}")    
"""Experiment 9 - Sum of List: Calculate the sum of all numbers in a list using a while loop."""

