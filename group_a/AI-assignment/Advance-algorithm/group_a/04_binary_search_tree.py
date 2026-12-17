# Binary Search Tree Operations:
# a) Construct a binary search tree of elements
# b) Search for a key element in the binary search tree
# c) Delete an element from the binary search tree

import sys

sys.setrecursionlimit(10_000)   # recursive versions need one call per element on large / already-sorted input


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    # ---------------- a) Construction (insertion) ----------------
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        # equal key: already present, ignore duplicate
        return node

    def construct(self, elements):
        for e in elements:
            self.insert(e)

    # ---------------- b) Search ----------------
    def search(self, key):
        """Return the path of keys visited and whether the key was found."""
        path = []
        node = self.root
        while node is not None:
            path.append(node.key)
            if key == node.key:
                return True, path
            node = node.left if key < node.key else node.right
        return False, path

    # ---------------- c) Deletion ----------------
    def delete(self, key):
        self.root, deleted = self._delete(self.root, key)
        return deleted

    def _delete(self, node, key):
        if node is None:
            return None, False
        if key < node.key:
            node.left, deleted = self._delete(node.left, key)
            return node, deleted
        if key > node.key:
            node.right, deleted = self._delete(node.right, key)
            return node, deleted

        # node.key == key: three cases
        if node.left is None:              # case 1 & 2: no child or only right child
            return node.right, True
        if node.right is None:             # case 2: only left child
            return node.left, True
        # case 3: two children -> replace with in-order successor
        successor = node.right
        while successor.left is not None:
            successor = successor.left
        node.key = successor.key
        node.right, _ = self._delete(node.right, successor.key)
        return node, True

    # ---------------- Display helpers ----------------
    def inorder(self):
        result = []

        def walk(node):
            if node:
                walk(node.left)
                result.append(node.key)
                walk(node.right)

        walk(self.root)
        return result

    def display(self, node="root", prefix="", is_left=True):
        """Print the tree sideways (right subtree on top)."""
        if node == "root":
            node = self.root
            if node is None:
                print("(empty tree)")
                return
        if node is None:
            return
        self.display(node.right, prefix + ("│   " if is_left else "    "), False)
        print(prefix + ("└── " if is_left else "┌── ") + str(node.key))
        self.display(node.left, prefix + ("    " if is_left else "│   "), True)


# ---------------- Main Program ----------------
if __name__ == "__main__":
    DEFAULT = [50, 30, 70, 20, 40, 60, 80, 35, 45, 65]

    text = input(f"Enter elements separated by space (Enter for {DEFAULT}): ").strip()
    elements = list(map(int, text.split())) if text else DEFAULT

    bst = BinarySearchTree()
    bst.construct(elements)
    print("\nConstructed BST:")
    bst.display()
    print("In-order (sorted):", bst.inorder())

    while True:
        print("\n1. Insert  2. Search  3. Delete  4. Display  5. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            bst.insert(int(input("Element to insert: ")))
            bst.display()
        elif choice == "2":
            key = int(input("Element to search: "))
            found, path = bst.search(key)
            print("Search path:", " -> ".join(map(str, path)) or "(empty tree)")
            print(f"{key} {'found' if found else 'not found'} in the BST")
        elif choice == "3":
            key = int(input("Element to delete: "))
            if bst.delete(key):
                print(f"{key} deleted. Tree now:")
                bst.display()
            else:
                print(f"{key} not found in the BST")
        elif choice == "4":
            bst.display()
            print("In-order:", bst.inorder())
        elif choice == "5":
            break
        else:
            print("Invalid choice")
