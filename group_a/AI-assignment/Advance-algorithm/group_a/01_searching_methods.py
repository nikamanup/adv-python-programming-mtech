# Searching Methods: Linear Search and Binary Search
# Each method is written in two ways: non-recursive (iterative) and recursive.

import sys

sys.setrecursionlimit(10_000)   # recursive versions need one call per element on large / already-sorted input


# ---------------- Linear Search ----------------

# Non-recursive linear search
def linear_search_iterative(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1


# Recursive linear search
def linear_search_recursive(arr, key, index=0):
    if index >= len(arr):          # reached end, key not found
        return -1
    if arr[index] == key:          # key found
        return index
    return linear_search_recursive(arr, key, index + 1)


# ---------------- Binary Search ----------------
# Binary search works only on a sorted list.

# Non-recursive binary search
def binary_search_iterative(arr, key):
    low = 0
    high = len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        if arr[mid] == key:
            return mid
        elif arr[mid] < key:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# Recursive binary search
def binary_search_recursive(arr, key, low, high):
    if low > high:                 # search space empty, key not found
        return -1
    mid = (low + high) // 2
    if arr[mid] == key:
        return mid
    elif arr[mid] < key:
        return binary_search_recursive(arr, key, mid + 1, high)
    else:
        return binary_search_recursive(arr, key, low, mid - 1)


def show_result(method, index):
    if index != -1:
        print(f"{method}: Element found at index {index}")
    else:
        print(f"{method}: Element not found")


# ---------------- Main Program ----------------
arr = list(map(int, input("Enter the elements separated by space: ").split()))
key = int(input("Enter the element to search: "))

print("\n--- Linear Search ---")
print("List:", arr)
show_result("Non-recursive", linear_search_iterative(arr, key))
show_result("Recursive    ", linear_search_recursive(arr, key))

sorted_arr = sorted(arr)
print("\n--- Binary Search ---")
print("Sorted list:", sorted_arr)
show_result("Non-recursive", binary_search_iterative(sorted_arr, key))
show_result("Recursive    ", binary_search_recursive(sorted_arr, key, 0, len(sorted_arr) - 1))
