# Sorting Methods:
# a) Bubble sort  b) Insertion sort  c) Quick sort  d) Merge sort
# e) Heap sort    f) Radix sort      g) Binary tree sort
# Every function returns a new sorted list and leaves the input list unchanged.

import sys

sys.setrecursionlimit(10_000)   # recursive versions need one call per element on large / already-sorted input


# ---------------- a) Bubble Sort ----------------
def bubble_sort(data):
    arr = data[:]
    n = len(arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:            # no swaps means the list is already sorted
            break
    return arr


# ---------------- b) Insertion Sort ----------------
def insertion_sort(data):
    arr = data[:]
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:   # shift larger elements one place right
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr


# ---------------- c) Quick Sort ----------------
def partition(arr, low, high):
    pivot = arr[high]              # last element is the pivot
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort_helper(arr, low, high):
    if low < high:
        p = partition(arr, low, high)
        quick_sort_helper(arr, low, p - 1)
        quick_sort_helper(arr, p + 1, high)


def quick_sort(data):
    arr = data[:]
    quick_sort_helper(arr, 0, len(arr) - 1)
    return arr


# ---------------- d) Merge Sort ----------------
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(data):
    if len(data) <= 1:
        return data[:]
    mid = len(data) // 2
    left = merge_sort(data[:mid])
    right = merge_sort(data[mid:])
    return merge(left, right)


# ---------------- e) Heap Sort ----------------
def heapify(arr, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    if left < n and arr[left] > arr[largest]:
        largest = left
    if right < n and arr[right] > arr[largest]:
        largest = right
    if largest != i:
        arr[i], arr[largest] = arr[largest], arr[i]
        heapify(arr, n, largest)


def heap_sort(data):
    arr = data[:]
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):     # build a max heap
        heapify(arr, n, i)
    for i in range(n - 1, 0, -1):           # move the largest element to the end
        arr[0], arr[i] = arr[i], arr[0]
        heapify(arr, i, 0)
    return arr


# ---------------- f) Radix Sort ----------------
# LSD radix sort for integers. Negative numbers are sorted separately.
def radix_sort_non_negative(arr):
    if not arr:
        return arr
    exp = 1
    while max(arr) // exp > 0:
        buckets = [[] for _ in range(10)]   # one bucket per digit 0-9
        for num in arr:
            buckets[(num // exp) % 10].append(num)
        arr = [num for bucket in buckets for num in bucket]
        exp *= 10
    return arr


def radix_sort(data):
    negatives = [-x for x in data if x < 0]
    positives = [x for x in data if x >= 0]
    negatives = [-x for x in reversed(radix_sort_non_negative(negatives))]
    return negatives + radix_sort_non_negative(positives)


# ---------------- g) Binary Tree Sort ----------------
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def insert(root, value):
    if root is None:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    else:                          # equal values go right, so duplicates are kept
        root.right = insert(root.right, value)
    return root


def inorder(root, result):
    if root is not None:
        inorder(root.left, result)
        result.append(root.value)
        inorder(root.right, result)


def binary_tree_sort(data):
    root = None
    for value in data:
        root = insert(root, value)
    result = []
    inorder(root, result)          # in-order traversal of a BST gives sorted order
    return result


# ---------------- Main Program ----------------
arr = list(map(int, input("Enter the elements separated by space: ").split()))
print("\nOriginal list:", arr)

methods = [
    ("a) Bubble sort     ", bubble_sort),
    ("b) Insertion sort  ", insertion_sort),
    ("c) Quick sort      ", quick_sort),
    ("d) Merge sort      ", merge_sort),
    ("e) Heap sort       ", heap_sort),
    ("f) Radix sort      ", radix_sort),
    ("g) Binary tree sort", binary_tree_sort),
]

for name, sort_function in methods:
    print(f"{name}: {sort_function(arr)}")
