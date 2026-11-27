# Experiment 12 - Convert List to Tuple: Convert a list to a tuple and vice versa.
# Conclusion: The program demonstrates conversion between mutable lists and immutable tuples.

def list_to_tuple(lst):
    """
    Converts a list to a tuple.

    Parameters:
    lst (list): The list to be converted.

    Returns:
    tuple: The converted tuple.
    """
    return tuple(lst)

# Example usage
original_list = [1, 2, 3, 4, 5]    
converted_tuple = list_to_tuple(original_list)
print("Original List:", original_list)
print("Converted Tuple:", converted_tuple)  
converted_list = list(converted_tuple)
print("Tuple converted back to List:", converted_list)
"""Experiment 12 - Convert List to Tuple: Convert a list into a tuple and display both values."""

