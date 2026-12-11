# Binary Tree Traversals using recursive and non-recursive functions:
# a) Preorder   b) Inorder   c) Postorder
#
# The tree is entered in level order. Use N for a missing child.
# Example:  1 2 3 4 5 N 6   builds
#
#            1
#          /   \
#         2     3
#        / \     \
#       4   5     6

from collections import deque


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


def build_tree(tokens):
    """Build a binary tree from a level-order list where 'N' means no node."""
    if not tokens or tokens[0].upper() == "N":
        return None
    root = Node(tokens[0])
    queue = deque([root])
    i = 1
    while queue and i < len(tokens):
        current = queue.popleft()
        if i < len(tokens) and tokens[i].upper() != "N":
            current.left = Node(tokens[i])
            queue.append(current.left)
        i += 1
        if i < len(tokens) and tokens[i].upper() != "N":
            current.right = Node(tokens[i])
            queue.append(current.right)
        i += 1
    return root


# ---------------- Recursive traversals ----------------
def preorder_recursive(node, result):
    if node:
        result.append(node.value)          # Root
        preorder_recursive(node.left, result)   # Left
        preorder_recursive(node.right, result)  # Right
    return result


def inorder_recursive(node, result):
    if node:
        inorder_recursive(node.left, result)    # Left
        result.append(node.value)          # Root
        inorder_recursive(node.right, result)   # Right
    return result


def postorder_recursive(node, result):
    if node:
        postorder_recursive(node.left, result)  # Left
        postorder_recursive(node.right, result) # Right
        result.append(node.value)          # Root
    return result


# ---------------- Non-recursive traversals (explicit stack) ----------------
def preorder_iterative(root):
    result = []
    if root is None:
        return result
    stack = [root]
    while stack:
        node = stack.pop()
        result.append(node.value)
        if node.right:                     # push right first so left is processed first
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return result


def inorder_iterative(root):
    result = []
    stack = []
    current = root
    while current or stack:
        while current:                     # go as far left as possible
            stack.append(current)
            current = current.left
        current = stack.pop()
        result.append(current.value)
        current = current.right
    return result


def postorder_iterative(root):
    """Two-stack method: stack2 ends up holding nodes in reverse postorder."""
    result = []
    if root is None:
        return result
    stack1, stack2 = [root], []
    while stack1:
        node = stack1.pop()
        stack2.append(node)
        if node.left:
            stack1.append(node.left)
        if node.right:
            stack1.append(node.right)
    while stack2:
        result.append(stack2.pop().value)
    return result


# ---------------- Main Program ----------------
if __name__ == "__main__":
    DEFAULT = "1 2 3 4 5 N 6 N N 7 8"
    text = input(f"Enter tree in level order, N for empty (Enter for '{DEFAULT}'): ").strip()
    root = build_tree((text or DEFAULT).split())

    print("\nTraversal      Recursive                Non-recursive")
    print("-" * 64)
    rows = [
        ("a) Preorder ", preorder_recursive(root, []), preorder_iterative(root)),
        ("b) Inorder  ", inorder_recursive(root, []), inorder_iterative(root)),
        ("c) Postorder", postorder_recursive(root, []), postorder_iterative(root)),
    ]
    for name, rec, itr in rows:
        print(f"{name}   {' '.join(rec):<24} {' '.join(itr)}")
