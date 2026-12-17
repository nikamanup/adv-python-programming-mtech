T = 3                                     # minimum degree

class Node:
    def __init__(self, leaf=True):
        self.keys, self.children, self.leaf = [], [], leaf

class BTree:
    def __init__(self):
        self.root = Node()

    def search(self, key, node=None):
        node = node or self.root
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1
        if i < len(node.keys) and key == node.keys[i]:
            return True
        return False if node.leaf else self.search(key, node.children[i])

    def split_child(self, parent, i):
        full = parent.children[i]
        right = Node(full.leaf)
        parent.keys.insert(i, full.keys[T - 1])
        parent.children.insert(i + 1, right)
        right.keys, full.keys = full.keys[T:], full.keys[:T - 1]
        if not full.leaf:
            right.children, full.children = full.children[T:], full.children[:T]

    def insert(self, key):
        if len(self.root.keys) == 2 * T - 1:      # grow in height
            new_root = Node(leaf=False)
            new_root.children.append(self.root)
            self.root = new_root
            self.split_child(new_root, 0)
        node = self.root
        while not node.leaf:
            i = 0
            while i < len(node.keys) and key > node.keys[i]:
                i += 1
            if len(node.children[i].keys) == 2 * T - 1:
                self.split_child(node, i)
                if key > node.keys[i]:
                    i += 1
            node = node.children[i]
        node.keys.append(key)
        node.keys.sort()

    def show(self, node=None, level=0):
        node = node or self.root
        print("  " * level + f"Level {level}: {node.keys}")
        for child in node.children:
            self.show(child, level + 1)

tree = BTree()
for k in map(int, input("Enter distinct keys: ").split()):
    tree.insert(k)
print(f"B-tree (minimum degree {T}):")
tree.show()
for k in map(int, input("Enter keys to search: ").split()):
    print(k, "found" if tree.search(k) else "not found")
