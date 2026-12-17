def linear_iterative(a, key):
    for i, x in enumerate(a):
        if x == key:
            return i
    return -1

def linear_recursive(a, key, i=0):
    if i == len(a):
        return -1
    return i if a[i] == key else linear_recursive(a, key, i + 1)

def binary_iterative(a, key):
    low, high = 0, len(a) - 1
    while low <= high:
        mid = (low + high) // 2
        if a[mid] == key:
            return mid
        if a[mid] < key:
            low = mid + 1
        else:
            high = mid - 1
    return -1

def binary_recursive(a, key, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if a[mid] == key:
        return mid
    if a[mid] < key:
        return binary_recursive(a, key, mid + 1, high)
    return binary_recursive(a, key, low, mid - 1)

def report(name, pos):
    print(f"{name}: not found" if pos < 0 else f"{name}: found at index {pos}")

a = list(map(int, input("Enter sorted elements: ").split()))
key = int(input("Enter key to search: "))
report("Linear search (iterative)", linear_iterative(a, key))
report("Linear search (recursive)", linear_recursive(a, key))
report("Binary search (iterative)", binary_iterative(a, key))
report("Binary search (recursive)", binary_recursive(a, key, 0, len(a) - 1))
