# Experiment 5 - Palindrome Check: Write a function that checks if a given string is a palindrome.
# Conclusion: The program demonstrates defining a function and checking a string using reverse comparison.

def palimdron(s):
    return s == s[::-1]

palindrome_string = input("Enter a string to check if it's a palindrome: ")
if palimdron(palindrome_string):
    print(f"'{palindrome_string}' is a palindrome.")
else:
    print(f"'{palindrome_string}' is not a palindrome.")
"""Experiment 5 - Palindrome Check: Check whether a given string reads the same forwards and backwards."""

