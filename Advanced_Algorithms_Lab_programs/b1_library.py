class Node:
    def __init__(self, key, book):
        self.key, self.book = key, book
        self.left = self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key, book):
        if self.root is None:
            self.root = Node(key, book)
            return
        cur = self.root
        while True:
            side = "left" if key < cur.key else "right"
            nxt = getattr(cur, side)
            if nxt is None:
                setattr(cur, side, Node(key, book))
                return
            cur = nxt

    def search(self, key):
        cur = self.root
        while cur and cur.key != key:
            cur = cur.left if key < cur.key else cur.right
        return cur.book if cur else None

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left
            succ = node.right
            while succ.left:
                succ = succ.left
            node.key, node.book = succ.key, succ.book
            node.right = self._delete(node.right, succ.key)
        return node

    def inorder(self, node):
        if node:
            yield from self.inorder(node.left)
            yield node.book
            yield from self.inorder(node.right)

class Library:
    def __init__(self):
        self.by_isbn, self.by_title = BST(), BST()   # two indexes

    def add(self, isbn, title, author):
        title_key = title.lower()
        if self.by_isbn.search(isbn) or self.by_title.search(title_key):
            return False
        book = (isbn, title, author)
        self.by_isbn.insert(isbn, book)
        self.by_title.insert(title_key, book)
        return True

    def remove(self, isbn):
        book = self.by_isbn.search(isbn)
        if book:
            self.by_isbn.delete(isbn)
            self.by_title.delete(book[1].lower())
        return book

def show(book):
    print("  %s | %s | %s" % book if book else "  Book not found")

def main():
    lib = Library()
    print("1.Add  2.Search ISBN  3.Search title  4.Delete  5.List  0.Exit")
    while True:
        ch = input("Choice: ")
        if ch == "1":
            ok = lib.add(input("ISBN: "), input("Title: "), input("Author: "))
            print("  Added" if ok else "  Duplicate ISBN or title")
        elif ch == "2":
            show(lib.by_isbn.search(input("ISBN: ")))
        elif ch == "3":
            show(lib.by_title.search(input("Title: ").lower()))
        elif ch == "4":
            book = lib.remove(input("ISBN: "))
            print("  Deleted: " + book[1] if book else "  Book not found")
        elif ch == "5":
            for b in lib.by_isbn.inorder(lib.by_isbn.root):
                show(b)
        elif ch == "0":
            break

if __name__ == "__main__":
    main()
