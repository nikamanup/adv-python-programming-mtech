
import math

# Function to calculate Euclidean Distance
def euclidean_distance(x1, y1, x2, y2):
    distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    return distance

# Function to calculate Manhattan Distance
def manhattan_distance(x1, y1, x2, y2):
    distance = abs(x2 - x1) + abs(y2 - y1)
    return distance

# Input coordinates
x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))

x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

# Calculate distances
euclidean = euclidean_distance(x1, y1, x2, y2)
manhattan = manhattan_distance(x1, y1, x2, y2)

# Display results
print("\nEuclidean Distance:", euclidean)
print("Manhattan Distance:", manhattan)
