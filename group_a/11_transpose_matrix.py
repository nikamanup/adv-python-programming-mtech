# Experiment 11 - Transpose Matrix: Find the transpose of a 2D list (matrix).
# Conclusion: The program demonstrates transforming a two-dimensional list using nested iteration.

def transpose_matrix(matrix):
    """
    Transposes a 2D list (matrix).

    Parameters:
    matrix (list of lists): The 2D list to be transposed.

    Returns:
    list of lists: The transposed 2D list.
    """
    if not matrix or not matrix[0]:
        return []

    # Using list comprehension to transpose the matrix
    transposed = [[matrix[j][i] for j in range(len(matrix))] for i in range(len(matrix[0]))]
    
    return transposed

# Example usage
original_matrix = [
    [1, 2, 3],  
    [4, 5, 6],
    [7, 8, 9]
]
transposed_matrix = transpose_matrix(original_matrix)
print("Original Matrix:")
for row in original_matrix:
    print(row)
print("\nTransposed Matrix:")
for row in transposed_matrix:
    print(row)  
"""Experiment 11 - Transpose Matrix: Find the transpose of a two-dimensional list (matrix)."""

