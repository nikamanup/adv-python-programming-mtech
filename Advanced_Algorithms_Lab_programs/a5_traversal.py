class Node:
    def __init__(self, key):
        self.key, self.left, self.right = key, None, None

def insert(root, key):
    if root is None:
        return Node(key)
    if key < root.key:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    return root

def preorder_rec(r, out):
    if r:
        out.append(r.key)
        preorder_rec(r.left, out)
        preorder_rec(r.right, out)
    return out

def inorder_rec(r, out):
    if r:
        inorder_rec(r.left, out)
        out.append(r.key)
        inorder_rec(r.right, out)
    return out

def postorder_rec(r, out):
    if r:
        postorder_rec(r.left, out)
        postorder_rec(r.right, out)
        out.append(r.key)
    return out

def preorder_iter(r):
    stack, out = [r] if r else [], []
    while stack:
        node = stack.pop()
        out.append(node.key)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return out

def inorder_iter(r):
    stack, out = [], []
    while r or stack:
        while r:
            stack.append(r)
            r = r.left
        r = stack.pop()
        out.append(r.key)
        r = r.right
    return out

def postorder_iter(r):                    # root-right-left, then reverse
    stack, out = [r] if r else [], []
    while stack:
        node = stack.pop()
        out.append(node.key)
        if node.left:
            stack.append(node.left)
        if node.right:
            stack.append(node.right)
    return out[::-1]

root = None
for k in map(int, input("Enter values: ").split()):
    root = insert(root, k)
print("Preorder  (recursive)    :", preorder_rec(root, []))
print("Preorder  (non-recursive):", preorder_iter(root))
print("Inorder   (recursive)    :", inorder_rec(root, []))
print("Inorder   (non-recursive):", inorder_iter(root))
print("Postorder (recursive)    :", postorder_rec(root, []))
print("Postorder (non-recursive):", postorder_iter(root))
