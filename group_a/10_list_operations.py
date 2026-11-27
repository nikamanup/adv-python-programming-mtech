# Experiment 10 - List Operations: Append elements to a list, sort it, and print the updated list.
# Conclusion: The program demonstrates appending elements, sorting a list, and displaying the result.

def append_element_in_list(lst, element):
    """
    Appends an element to the end of a list.

    Parameters:
    lst (list): The list to which the element will be appended.
    element: The element to append to the list.

    Returns:
    list: The updated list with the new element appended.
    """
    lst.append(element)
    return lst

# Example usage
my_list = [3, 1, 2]
for new_element in (4, 5):
    append_element_in_list(my_list, new_element)
my_list.sort()
print(f"The sorted list after appending elements is: {my_list}")

"""Experiment 10 - List Operations: Append an element to a list and display the updated list."""

