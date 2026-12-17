class Node:
    def __init__(self, key):
        self.key, self.left, self.right = key, None, None

def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    return root

def search(root, key):
    while root and root.key != key:
        root = root.left if key < root.key else root.right
    return root is not None

def delete(root, key):
    if root is None:
        return None
    if key < root.key:
        root.left = delete(root.left, key)
    elif key > root.key:
        root.right = delete(root.right, key)
    else:
        if root.left is None:             # 0 or 1 child
            return root.right
        if root.right is None:
            return root.left
        succ = root.right                 # 2 children
        while succ.left:
            succ = succ.left              # inorder successor
        root.key = succ.key
        root.right = delete(root.right, succ.key)
    return root

def inorder(root):
    return inorder(root.left) + [root.key] + inorder(root.right) if root else []

root = None
for k in map(int, input("Enter elements: ").split()):
    root = insert(root, k)
print("Inorder:", inorder(root))
k = int(input("Key to search: "))
print(k, "found" if search(root, k) else "not found")
for k in map(int, input("Keys to delete: ").split()):
    if not search(root, k):
        print(k, "not found")
        continue
    root = delete(root, k)
    print(f"Inorder after deleting {k}:", inorder(root))
