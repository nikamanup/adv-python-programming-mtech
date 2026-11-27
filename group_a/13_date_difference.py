# Experiment 13 - Date Difference: Calculate the number of days between two dates.
# Conclusion: The program demonstrates parsing dates and calculating a difference with datetime.

from datetime import date

first_date = date.fromisoformat(input("Enter first date (YYYY-MM-DD): "))
second_date = date.fromisoformat(input("Enter second date (YYYY-MM-DD): "))
print(f"Number of days between dates: {abs((second_date - first_date).days)}")
"""Experiment 13 - Date Difference: Calculate the number of days between two dates."""

