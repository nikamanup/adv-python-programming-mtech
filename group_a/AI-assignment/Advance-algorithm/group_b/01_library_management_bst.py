# Library Management System using Binary Search Trees
#
# Books are stored in two BSTs so both kinds of lookup are a binary search:
#   * isbn_tree  : keyed by ISBN (unique)
#   * title_tree : keyed by (lower-case title, ISBN), so books that share a
#                  title can still be stored side by side
# The catalogue is saved to library_books.json next to this file, so it is
# kept between runs.

import json
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "library_books.json")

SAMPLE_BOOKS = [
    ("9780262046305", "Introduction to Algorithms", "Cormen, Leiserson, Rivest, Stein", 2022),
    ("9780134685991", "Effective Java", "Joshua Bloch", 2018),
    ("9781492051367", "Fluent Python", "Luciano Ramalho", 2022),
    ("9780132350884", "Clean Code", "Robert C. Martin", 2008),
    ("9780201633610", "Design Patterns", "Gamma, Helm, Johnson, Vlissides", 1994),
    ("9781593279288", "Python Crash Course", "Eric Matthes", 2019),
    ("9780321573513", "Algorithms", "Robert Sedgewick, Kevin Wayne", 2011),
]


class Book:
    def __init__(self, isbn, title, author, year):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.year = year

    def to_dict(self):
        return {"isbn": self.isbn, "title": self.title, "author": self.author, "year": self.year}

    def __str__(self):
        return f"[{self.isbn}] {self.title} by {self.author} ({self.year})"


class Node:
    def __init__(self, key, book):
        self.key = key
        self.book = book
        self.left = None
        self.right = None


class BST:
    """A plain binary search tree mapping key -> Book."""

    def __init__(self):
        self.root = None
        self.size = 0

    def insert(self, key, book):
        if self.root is None:
            self.root = Node(key, book)
            self.size += 1
            return True
        node = self.root
        while True:
            if key == node.key:
                return False                      # duplicate key
            branch = "left" if key < node.key else "right"
            child = getattr(node, branch)
            if child is None:
                setattr(node, branch, Node(key, book))
                self.size += 1
                return True
            node = child

    def search(self, key):
        """Binary search on the tree. Returns (book or None, comparisons)."""
        node, steps = self.root, 0
        while node:
            steps += 1
            if key == node.key:
                return node.book, steps
            node = node.left if key < node.key else node.right
        return None, steps

    def delete(self, key):
        self.root, deleted = self._delete(self.root, key)
        if deleted:
            self.size -= 1
        return deleted

    def _delete(self, node, key):
        if node is None:
            return None, False
        if key < node.key:
            node.left, d = self._delete(node.left, key)
            return node, d
        if key > node.key:
            node.right, d = self._delete(node.right, key)
            return node, d
        if node.left is None:
            return node.right, True
        if node.right is None:
            return node.left, True
        succ = node.right                         # in-order successor
        while succ.left:
            succ = succ.left
        node.key, node.book = succ.key, succ.book
        node.right, _ = self._delete(node.right, succ.key)
        return node, True

    def inorder(self):
        result, stack, node = [], [], self.root
        while stack or node:
            while node:
                stack.append(node)
                node = node.left
            node = stack.pop()
            result.append(node.book)
            node = node.right
        return result

    def height(self, node="root"):
        if node == "root":
            node = self.root
        if node is None:
            return 0
        return 1 + max(self.height(node.left), self.height(node.right))


class Library:
    def __init__(self):
        self.isbn_tree = BST()
        self.title_tree = BST()

    @staticmethod
    def title_key(title, isbn):
        return (title.strip().lower(), isbn)

    def add_book(self, book):
        if not self.isbn_tree.insert(book.isbn, book):
            return False
        self.title_tree.insert(self.title_key(book.title, book.isbn), book)
        return True

    def find_by_isbn(self, isbn):
        return self.isbn_tree.search(isbn)

    def find_by_title(self, title):
        """Binary search on the title tree; returns every book with that exact title."""
        target = title.strip().lower()
        matches, steps = [], 0

        def walk(node):
            nonlocal steps
            if node is None:
                return
            steps += 1
            if target < node.key[0]:
                walk(node.left)
            elif target > node.key[0]:
                walk(node.right)
            else:                                 # same title: duplicates may be on either side
                walk(node.left)
                matches.append(node.book)
                walk(node.right)

        walk(self.title_tree.root)
        return matches, steps

    def find_by_title_prefix(self, prefix):
        """Books whose title starts with prefix; prunes subtrees that cannot match."""
        p = prefix.strip().lower()
        result = []

        def walk(node):
            if node is None:
                return
            t = node.key[0]
            if t >= p:                            # left subtree may still hold matches
                walk(node.left)
            if t.startswith(p):
                result.append(node.book)
            if t < p or t.startswith(p):          # right subtree may still hold matches
                walk(node.right)

        walk(self.title_tree.root)
        return result

    def delete_book(self, isbn):
        book, _ = self.isbn_tree.search(isbn)
        if book is None:
            return None
        self.isbn_tree.delete(isbn)
        self.title_tree.delete(self.title_key(book.title, book.isbn))
        return book

    # ---------- persistence ----------
    def save(self, path=DATA_FILE):
        with open(path, "w", encoding="utf-8") as f:
            json.dump([b.to_dict() for b in self.isbn_tree.inorder()], f, indent=2)

    def load(self, path=DATA_FILE):
        if not os.path.exists(path):
            return False
        with open(path, encoding="utf-8") as f:
            for d in json.load(f):
                self.add_book(Book(d["isbn"], d["title"], d["author"], d["year"]))
        return True


def print_books(books):
    if not books:
        print("  (no books)")
    for b in books:
        print("  ", b)


def main():
    lib = Library()
    if lib.load():
        print(f"Loaded {lib.isbn_tree.size} books from {os.path.basename(DATA_FILE)}")
    else:
        for isbn, title, author, year in SAMPLE_BOOKS:
            lib.add_book(Book(isbn, title, author, year))
        lib.save()
        print(f"Created a new catalogue with {len(SAMPLE_BOOKS)} sample books")

    menu = """
========== LIBRARY MANAGEMENT SYSTEM ==========
1. Insert a new book
2. Search a book by ISBN
3. Search books by title (exact)
4. Search books by title prefix
5. Delete a book (by ISBN)
6. List all books sorted by ISBN
7. List all books sorted by title
8. Tree statistics
9. Exit
"""
    while True:
        print(menu)
        choice = input("Enter choice: ").strip()
        if choice == "1":
            isbn = input("ISBN   : ").strip()
            title = input("Title  : ").strip()
            author = input("Author : ").strip()
            year = input("Year   : ").strip()
            if not isbn or not title:
                print("ISBN and title are required")
                continue
            if lib.add_book(Book(isbn, title, author, int(year) if year.isdigit() else year)):
                lib.save()
                print("Book added.")
            else:
                print("A book with this ISBN already exists.")
        elif choice == "2":
            book, steps = lib.find_by_isbn(input("ISBN to search: ").strip())
            print(f"Found: {book}" if book else "No book with that ISBN.")
            print(f"(binary search took {steps} comparisons)")
        elif choice == "3":
            books, steps = lib.find_by_title(input("Title to search: "))
            print_books(books)
            print(f"(binary search visited {steps} nodes)")
        elif choice == "4":
            print_books(lib.find_by_title_prefix(input("Title starts with: ")))
        elif choice == "5":
            book = lib.delete_book(input("ISBN to delete: ").strip())
            if book:
                lib.save()
                print(f"Deleted: {book}")
            else:
                print("No book with that ISBN.")
        elif choice == "6":
            print_books(lib.isbn_tree.inorder())
        elif choice == "7":
            print_books(lib.title_tree.inorder())
        elif choice == "8":
            print(f"Books: {lib.isbn_tree.size}")
            print(f"ISBN tree height : {lib.isbn_tree.height()}")
            print(f"Title tree height: {lib.title_tree.height()}")
        elif choice == "9":
            print("Goodbye!")
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
