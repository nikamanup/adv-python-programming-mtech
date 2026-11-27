# Experiment 14 - Dictionary Operations: Create a dictionary, update a value, and iterate over keys and values.
# Conclusion: The program demonstrates updating dictionary values and iterating through key-value pairs.

student = {"name": "Anup", "course": "Python", "marks": 85}
print("Original dictionary:", student)
student["marks"] = 90
student["city"] = "Pune"
print("Updated dictionary:", student)
for key, value in student.items():
    print(f"{key}: {value}")
"""Experiment 14 - Dictionary Operations: Create a dictionary, update a value, and iterate over keys and values."""

