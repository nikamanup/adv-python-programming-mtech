# Experiment 7 - Leap Year Check: Check if a given year is a leap year using boolean expressions.
# Conclusion: The program demonstrates combining boolean conditions to validate a leap year.

def leap_year(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
    

year_input = int(input("Enter a year to check if it's a leap year: "))
if leap_year(year_input):
    print(f"{year_input} is a leap year.") 
else:
    print(f"{year_input} is not a leap year.")
"""Experiment 7 - Leap Year Check: Determine whether a year is a leap year using boolean expressions."""

