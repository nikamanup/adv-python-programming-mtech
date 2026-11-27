
# ==================== DICTIONARY PART ====================
print("========== DICTIONARY OPERATIONS ==========")

dictionary = {
    'a': 5,
    'b': 2,
    'c': 3
}

dictionary1 = {
    'c': 5,
    'd': 2,
    'e': 3
}

print("dictionary  :", dictionary)
print("dictionary1 :", dictionary1)

# Merge using unpacking (**): creates a new dict, originals stay unchanged.
# For duplicate keys, the value from the right-hand dict wins.
print("merging two dictionaries using ** unpacking :", {**dictionary, **dictionary1})

# Merge using update(): modifies dictionary1 in place
dictionary1.update(dictionary)
print("merging two dictionaries using update() :", dictionary1)

print("dictionary get ", dictionary.get('z', 100))  # returns 5
# Merge using the | operator (Python 3.9+): creates a new dict
print("merging two dictionaries using | operator :", dictionary1 | dictionary)

# Merge by adding the values of keys present in both dictionaries
result1 = dictionary1.copy()
for key, value in dictionary.items():
    if key in result1:
        result1[key] += value
    else:
        result1[key] = value
print("merging two dictionaries with sum of values :", result1)

for key in dictionary:
    print(f"key: {key}, value: {dictionary[key]}")
# Sort the dictionary values in descending order
print("dictionary values sorted in descending order :", sorted(dictionary.values(), reverse=True))

# ==================== LIST PART ====================
print()
print("========== LIST OPERATIONS ==========")

list1 = [1, 2, 3, 4, 5]
list2 = [5, 6, 7, 8, 9, 10]
list_merged = [1, 2, 3, 4, 5, [6, 7, 8, 9, 10]]


print("list1       :", list1)
print("list2       :", list2)
print("list_merged :", list_merged)

# Access an element by index (index starts at 0)
print("element at index 3 of list1 :", list1[3])

# Sort in descending order: sorted() returns a new list, list1 stays unchanged
#list1.sort(reverse=True)
sorted_list1 = sorted(list1, reverse=True)
print("list1 sorted in descending order :", sorted_list1)

# Merge using unpacking (*): prints the elements of both lists
print("merging two lists using * unpacking :", *list1, *list2)

# Merge, remove duplicates using set(), then sort in descending order
#list3=sorted(list(set(list1+list2)),reverse=True)
list3 = list(set(list1 + list2))
list3.sort(reverse=True)
print("merged list without duplicates in descending order :", list3)

# Flatten a nested list: all elements except the last + unpacked last (inner) list
print("flattened nested list :", [*list_merged[:-1], *list_merged[-1]])

# Merge using extend(): modifies list1 in place (kept last so the steps above see the original list1)
list1.extend(list2)
print("merging two lists using extend() :", list1)

#tuple
my_tuple = (1, 2, 3, 4, 5)
print("my_tuple :", my_tuple)

my_tuple1 = (5, 6, 7, 8, 9, 10)
print("my_tuple1 :", my_tuple1)

print("merging two tuples using * unpacking :", (*my_tuple, *my_tuple1))

print("merging two tuples using + operator :", my_tuple + my_tuple1)

print("merging two tuples using tuple() constructor :", tuple(list(my_tuple) + list(my_tuple1)))
print("merging two tuples using tuple() constructor and unpacking :", tuple([*my_tuple, *my_tuple1]))

print("merging two tuples using tuple() constructor and unpacking with set() to remove duplicates :", tuple(set([*my_tuple, *my_tuple1])))

print("merging two tuples using tuple() constructor and unpacking with set() to remove duplicates and sorted in descending order :", tuple(sorted(set([*my_tuple, *my_tuple1]), reverse=True)))

#adding values of tuples
result_tuple = tuple(a + b for a, b in zip(my_tuple, my_tuple1))
print("adding values of two tuples :", result_tuple)

#adding values in tuple
print("adding values in tuple :", sum(my_tuple))

# ==================== SET PART ====================
print()
print("========== SET OPERATIONS ==========")       

is_old=True
if is_old:
    print("You are old enough to vote.")
elif not is_old:
    print("You are not old enough to vote.")

can_vote=" if is_old else" if is_old else "You are not old enough to vote."
print("can_vote :", can_vote)

for i in "Hello How are you".split():
    print("i :", i)

my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
sum_of_numbers = 0
for i in my_list:
    sum_of_numbers += i 
print("sum_of_numbers :", sum_of_numbers)  


def fibonacci(n):
    if n <= 1:
        return n

    return fibonacci(n-1) + fibonacci(n-2)
print("fibonacci(5) :", fibonacci(5))  # Output: 5    


def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)
print("factorial(5) :", factorial(5))  # Output: 120


#Depth first search (DFS) algorithm tree traversal
def dfs(graph, start, visited=None):
    if visited is None:
        visited = set()
    visited.add(start)
    print(start, end=' ')
    for neighbor in graph[start]:
        if neighbor not in visited:
            dfs(graph, neighbor, visited)
    return visited


dfs_graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}

print("DFS traversal starting from node 'A':")
dfs(dfs_graph, 'A')  # Output: A B D E F C

#Depth first search (DFS) algorithm tree traversal using stack
def dfs_stack(graph, start):
    visited = set()
    stack = [start]

    while stack:
        vertex = stack.pop()
        if vertex not in visited:
            print(vertex, end=' ')
            visited.add(vertex)
            stack.extend(reversed(graph[vertex]))  # Add neighbors to stack in reverse order

    return visited

dfs_stack_graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'], 
    'C': ['F'],
    'D': [],
    'E': ['F'],
    'F': []
}   

print("\nDFS traversal using stack starting from node 'A':")
dfs_stack(dfs_stack_graph, 'A')  # Output: A C F B E

#detceting cycle in directed graph using DFS
def has_cycle(graph):
    visited = set()
    rec_stack = set()

    def dfs(v):
        visited.add(v)
        rec_stack.add(v)

        for neighbor in graph[v]:
            if neighbor not in visited:
                if dfs(neighbor):
                    return True
            elif neighbor in rec_stack:
                return True

        rec_stack.remove(v)
        return False

    for node in graph:
        if node not in visited:
            if dfs(node):
                return True
    return False    

directed_graph_with_cycle = {
    'A': ['B'],
    'B': ['C'],
    'C': ['A'],  # Cycle here
    'D': ['E'],
    'E': []
}   
directed_graph_without_cycle = {
    'A': ['B'],
    'B': ['C'],
    'C': [],
    'D': ['E'],
    'E': []
}
print("\nDoes the directed graph with cycle have a cycle? :", has_cycle(directed_graph_with_cycle))  # Output: True
print("Does the directed graph without cycle have a cycle? :", has_cycle(directed_graph_without_cycle))  # Output: False

#highest repeatable substring in a string
def highest_repeatable_substring(s):
    n = len(s)
    substr_count = {}

    # Generate all possible substrings
    for i in range(n):
        for j in range(i + 1, n + 1):
            substr = s[i:j]
            if substr in substr_count:
                substr_count[substr] += 1
            else:
                substr_count[substr] = 1

    # Find the substring with the highest count
    max_count = 0
    max_substr = ""
    for substr, count in substr_count.items():
        if count > max_count:
            max_count = count
            max_substr = substr

    return max_substr, max_count

highest_substr, count = highest_repeatable_substring("abcabcabc")
print("\nHighest repeatable substring in 'abcabcabc' :", highest_substr, "Count :", count)  # Output: "abc", Count: 3 




 #two sum problem
def two_sum(nums, target):        
    num_to_index = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_to_index:
            return [num_to_index[complement], i]
        num_to_index[num] = i
    return []    

# Longest Substring Without Repeating Characters
def length_of_longest_substring(s):
    char_index_map = {}
    start = max_length = 0

    for end, char in enumerate(s):
        if char in char_index_map and char_index_map[char] >= start:
            start = char_index_map[char] + 1
        char_index_map[char] = end
        max_length = max(max_length, end - start + 1)

    return max_length


letters = "pwwkew"
print(f"Length of longest substring without repeating characters in {letters} :", length_of_longest_substring(letters))  # Output: 3 ("wke")
   
#Median of Two Sorted Arrays
def find_median_sorted_arrays(nums1, nums2):
    merged = sorted(nums1 + nums2)
    n = len(merged)
    mid = n // 2

    if n % 2 == 0:
        return (merged[mid - 1] + merged[mid]) / 2
    else:
        return merged[mid]


class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy = ListNode(0)
        current = dummy
        carry = 0

        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            total = val1 + val2 + carry
            carry = total // 10
            current.next = ListNode(total % 10)
            current = current.next

            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next

        return dummy.next       


#Longest Palindromic Substring
def longest_palindromic_substring(s):
    if len(s) < 1:
        return ""

    start = end = 0

    for i in range(len(s)):
        len1 = expand_around_center(s, i, i)      # Odd length palindromes
        len2 = expand_around_center(s, i, i + 1)  # Even length palindromes
        max_len = max(len1, len2)

        if max_len > (end - start):
            start = i - (max_len - 1) // 2
            end = i + max_len // 2

    return s[start:end + 1]

def expand_around_center(s, left, right):
    while left >= 0 and right < len(s) and s[left] == s[right]:
        left -= 1
        right += 1
    return right - left - 1


#String to Integer (atoi)
def my_atoi(s):
    s = s.strip()
    if not s:
        return 0

    sign = 1
    if s[0] in ('-', '+'):
        sign = -1 if s[0] == '-' else 1
        s = s[1:]

    result = 0
    for char in s:
        if char.isdigit():
            result = result * 10 + int(char)
        else:
            break

    result *= sign
    INT_MAX, INT_MIN = 2**31 - 1, -2**31
    if result < INT_MIN:
        return INT_MIN
    if result > INT_MAX:
        return INT_MAX

    return result

#Regular Expression Matching
def is_match(s, p):
    m, n = len(s), len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True

    for j in range(1, n + 1):
        if p[j - 1] == '*':
            dp[0][j] = dp[0][j - 2]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j - 1] == s[i - 1] or p[j - 1] == '.':
                dp[i][j] = dp[i - 1][j - 1]
            elif p[j - 1] == '*':
                dp[i][j] = dp[i][j - 2] or (dp[i - 1][j] and (s[i - 1] == p[j - 2] or p[j - 2] == '.'))

    return dp[m][n]

list1 = [1, 2, 3, 4, 5]
list2 = [5, 6, 7, 8, 9]

lis3=[*list1, *list2]  # Merges the two lists into a single list
print("merging two lists using * unpacking :", lis3)

#Merge Two Sorted Lists
def merge_two_sorted_lists(l1, l2):
    dummy = ListNode(0)
    current = dummy

    while l1 and l2:
        if l1.val < l2.val:
            current.next = l1
            l1 = l1.next
        else:
            current.next = l2
            l2 = l2.next
        current = current.next

    current.next = l1 if l1 else l2

    return dummy.next

#Letter Combinations of a Phone Number
def letter_combinations(digits):
    if not digits:
        return []

    phone_map = {
        '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',
        '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz'
    }

    result = []

    def backtrack(index, path):
        if index == len(digits):
            result.append("".join(path))
            return

        possible_letters = phone_map[digits[index]]
        for letter in possible_letters:
            path.append(letter)
            backtrack(index + 1, path)
            path.pop()

    backtrack(0, [])
    return result


print("list1 practice      :", list1[::-2]) #list[ start:stop:step]  # Output: [5, 3]

s="abcabac"
frequency = {}
for i,ch in enumerate(s):
    frequency[ch] = frequency.get(ch, 0) + 1
#frequency = dict(sorted(frequency.items(),reverse=True,key=lambda x:x[1]))    
print("frequency of characters in string :", frequency)  # Output: {'a': 3, 'b': 2, 'c': 2}

test_string = "abcde"
print("The original string is : " + test_string[1::])


# Palindrome Number
def is_palindrome(num):
    return str(num) == str(num)[::-1] 

#roman to integer
def roman_to_integer(s):
    roman_dict = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
    total = 0
    prev_value = 0

    for char in reversed(s):
        value = roman_dict[char]
        if value < prev_value:
            total -= value
        else:
            total += value
        prev_value = value

    return total  

my_str = "aab"
print("The original string is : " + str(my_str)[::-1])


def higest_even_number(*args):
    return max(n if n % 2 == 0 else n - 1 for n in args)


highest_even = higest_even_number(1, 2, 3, 4, 5, 6)
print("The highest even number is :", highest_even)  # Output: 6 

def multiplyByTwo(num):
    return num * 2

def isEven(num):
    return num % 2 == 0 

print("map demo:",list(map(lambda x:x*2,[2,3,7,4])))  # Output: [2, 4, 6, 8, 10]
print("filter demo:",list(filter(lambda x: x % 2 == 0, [1, 2, 3, 4, 5, 6])))  # Output: [2, 4, 6]
print("map demo using function:",list(map(multiplyByTwo,[2,3,7,4])))  # Output: [4, 6, 14, 8]
print("filter demo using function:",list(filter(isEven, [1, 2, 3, 4, 5, 6])))  # Output: [2, 4, 6]

#list of emplyee objects who belong to different departments and filter them based on department and calculate the average salary of employees in that department using map and filter
class Employee:
    def __init__(self, name, department, salary):
        self.name = name
        self.department = department
        self.salary = salary    

print("========== EMPLOYEE DEPARTMENT FILTER AND AVERAGE SALARY ==========")
employees = [
    Employee("Alice", "HR", 50000),
    Employee("Bob", "Engineering", 70000),
    Employee("Charlie", "HR", 55000),
    Employee("David", "Engineering", 80000),
    Employee("Eve", "HR", 60000),   
]

print("Average salary of employees in HR department :", sum(map(lambda x: x.salary, filter(lambda x: x.department == "HR", employees))) / len(list(filter(lambda x: x.department == "HR", employees))))  # Output: 55000.0
print("highest salary of employees in Engineering department :", max(map(lambda x: x.salary, filter(lambda x: x.department == "Engineering", employees))))  # Output: 80000
print("second highest salary of employees in Engineering department :", sorted(map(lambda x: x.salary, filter(lambda x: x.department == "Engineering", employees)), reverse=True)[1])  # Output: 70000