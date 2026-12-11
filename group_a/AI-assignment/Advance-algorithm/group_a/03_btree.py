# B-Tree Operations:
# a) Insertion into a B-tree   b) Searching in a B-tree
#
# A B-tree of minimum degree t has these properties:
#   * every node holds at most 2t-1 keys
#   * every node except the root holds at least t-1 keys
#   * all leaves are at the same depth
# Insertion uses the "split full child on the way down" method, so the
# tree never needs a second pass upwards.


class BTreeNode:
    def __init__(self, leaf=True):
        self.keys = []
        self.children = []
        self.leaf = leaf


class BTree:
    def __init__(self, t=2):
        if t < 2:
            raise ValueError("Minimum degree t must be at least 2")
        self.t = t
        self.root = BTreeNode(leaf=True)

    # ---------------- b) Searching ----------------
    def search(self, key, node=None):
        """Return (node, index) if key is found, otherwise None."""
        if node is None:
            node = self.root
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1
        if i < len(node.keys) and node.keys[i] == key:
            return node, i
        if node.leaf:
            return None
        return self.search(key, node.children[i])

    # ---------------- a) Insertion ----------------
    def insert(self, key):
        root = self.root
        if len(root.keys) == 2 * self.t - 1:      # root is full: tree grows in height
            new_root = BTreeNode(leaf=False)
            new_root.children.append(root)
            self.split_child(new_root, 0)
            self.root = new_root
        self.insert_non_full(self.root, key)

    def split_child(self, parent, i):
        """Split the full child parent.children[i] into two nodes."""
        t = self.t
        full = parent.children[i]
        right = BTreeNode(leaf=full.leaf)

        middle_key = full.keys[t - 1]
        right.keys = full.keys[t:]                # upper t-1 keys move right
        full.keys = full.keys[:t - 1]             # lower t-1 keys stay
        if not full.leaf:
            right.children = full.children[t:]
            full.children = full.children[:t]

        parent.keys.insert(i, middle_key)         # middle key moves up
        parent.children.insert(i + 1, right)

    def insert_non_full(self, node, key):
        i = len(node.keys) - 1
        if node.leaf:
            node.keys.append(None)
            while i >= 0 and key < node.keys[i]:  # shift larger keys right
                node.keys[i + 1] = node.keys[i]
                i -= 1
            node.keys[i + 1] = key
        else:
            while i >= 0 and key < node.keys[i]:
                i -= 1
            i += 1
            if len(node.children[i].keys) == 2 * self.t - 1:
                self.split_child(node, i)
                if key > node.keys[i]:
                    i += 1
            self.insert_non_full(node.children[i], key)

    # ---------------- Display helpers ----------------
    def display(self, node=None, level=0):
        if node is None:
            node = self.root
        print("    " * level + f"Level {level}: {node.keys}")
        for child in node.children:
            self.display(child, level + 1)

    def inorder(self, node=None):
        if node is None:
            node = self.root
        result = []
        for i, key in enumerate(node.keys):
            if not node.leaf:
                result.extend(self.inorder(node.children[i]))
            result.append(key)
        if not node.leaf:
            result.extend(self.inorder(node.children[-1]))
        return result


# ---------------- Main Program ----------------
if __name__ == "__main__":
    DEFAULT_KEYS = [10, 20, 5, 6, 12, 30, 7, 17, 3, 25, 40, 1]

    t_text = input("Enter minimum degree t of the B-tree (Enter for 3): ").strip()
    tree = BTree(int(t_text) if t_text else 3)

    keys_text = input(f"Enter keys to insert separated by space (Enter for {DEFAULT_KEYS}): ").strip()
    keys = list(map(int, keys_text.split())) if keys_text else DEFAULT_KEYS

    for k in keys:
        tree.insert(k)
    print(f"\nB-tree after inserting {keys} (t = {tree.t}):")
    tree.display()
    print("In-order keys:", tree.inorder())

    while True:
        print("\n1. Insert a key  2. Search a key  3. Display tree  4. Exit")
        choice = input("Enter choice: ").strip()
        if choice == "1":
            tree.insert(int(input("Key to insert: ")))
            tree.display()
        elif choice == "2":
            key = int(input("Key to search: "))
            found = tree.search(key)
            if found:
                node, index = found
                print(f"Key {key} found in node {node.keys} at position {index}")
            else:
                print(f"Key {key} not found")
        elif choice == "3":
            tree.display()
        elif choice == "4":
            break
        else:
            print("Invalid choice")
