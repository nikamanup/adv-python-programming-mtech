"""Library Management System demonstrating Python OOP concepts."""

from functools import wraps


class LibraryError(Exception):
    """Base class for library errors."""


class BookUnavailableError(LibraryError):
    pass


class Book:
    total_books = 0

    def __init__(self, book_id, title, author):
        self.book_id, self.title, self.author = book_id, title, author
        self.__available = True  # data hiding
        Book.total_books += 1

    @property
    def is_available(self):
        return self.__available

    def issue(self):
        if not self.__available:
            raise BookUnavailableError(f"'{self.title}' is already issued")
        self.__available = False

    def return_book(self):
        self.__available = True

    def __str__(self):
        status = "Available" if self.is_available else "Issued"
        return f"{self.book_id}: {self.title} by {self.author} ({status})"


class Member:
    MAX_BOOKS = 3

    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed_books = []

    def borrowing_message(self, book):
        return f"{self.name} borrowed '{book.title}'."

    def __len__(self):
        return len(self.borrowed_books)


class Student(Member):
    def borrowing_message(self, book):
        return f"Student {self.name} borrowed '{book.title}' for study."


class Faculty(Member):
    MAX_BOOKS = 5

    def borrowing_message(self, book):
        return f"Faculty member {self.name} borrowed '{book.title}' for research."


class Librarian(Member):
    def borrowing_message(self, book):
        return f"Librarian {self.name} processed '{book.title}'."


class LibraryIterator:
    def __init__(self, books):
        self.books, self.position = books, 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.position >= len(self.books):
            raise StopIteration
        book = self.books[self.position]
        self.position += 1
        return book


def librarian_only(method):
    @wraps(method)
    def wrapper(self, member, *args):
        if not isinstance(member, Librarian):
            raise PermissionError("Only a librarian can perform this operation")
        return method(self, member, *args)
    return wrapper


class Library:
    def __init__(self, name):
        self.name, self.books, self.members = name, [], []

    def add_book(self, book):
        self.books.append(book)

    def register_member(self, member):
        self.members.append(member)

    def find_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        raise LibraryError(f"Book '{book_id}' was not found")

    def issue_book(self, member, book_id):
        book = self.find_book(book_id)
        if len(member) >= member.MAX_BOOKS:
            raise LibraryError(f"{member.name} reached the borrowing limit")
        book.issue(); member.borrowed_books.append(book)
        return member.borrowing_message(book)  # polymorphism

    def return_book(self, member, book_id):
        book = self.find_book(book_id)
        if book not in member.borrowed_books:
            raise LibraryError("This member did not borrow that book")
        member.borrowed_books.remove(book); book.return_book()
        return f"{member.name} returned '{book.title}'."

    @librarian_only
    def remove_book(self, member, book_id):
        book = self.find_book(book_id)
        if not book.is_available:
            raise LibraryError("Issued books cannot be removed")
        self.books.remove(book)

    def available_books(self):  # generator
        yield from (book for book in self.books if book.is_available)

    def __iter__(self):
        return LibraryIterator(self.books)


def seed_data(library):
    """Add a few records so the application is useful on first launch."""
    library.add_book(Book("B1", "Python Programming", "R. Sharma"))
    library.add_book(Book("B2", "Clean Code", "R. Martin"))
    library.register_member(Student("S1", "Anup"))
    library.register_member(Faculty("F1", "Dr. Rao"))
    library.register_member(Librarian("L1", "Mohan"))


def show_books(library, available_only=False):
    books = library.available_books() if available_only else iter(library)
    print("\nBooks:")
    for book in books:
        print(" ", book)


def choose_member(library):
    member_id = input("Member ID: ").strip()
    for member in library.members:
        if member.member_id == member_id:
            return member
    print("Member not found.")
    return None


def interactive_app():
    library = Library("Central Library")
    seed_data(library)
    while True:
        print("\n=== CENTRAL LIBRARY ===")
        print("1. List all books")
        print("2. List available books")
        print("3. Add a book")
        print("4. Register a member")
        print("5. Issue a book")
        print("6. Return a book")
        print("7. Remove a book (librarian)")
        print("8. Show members")
        print("0. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                show_books(library)
            elif choice == "2":
                show_books(library, available_only=True)
            elif choice == "3":
                book_id = input("Book ID: ").strip()
                library.add_book(Book(book_id, input("Title: ").strip(), input("Author: ").strip()))
                print("Book added.")
            elif choice == "4":
                member_id = input("Member ID: ").strip()
                name = input("Name: ").strip()
                kind = input("Type (student/faculty/librarian): ").strip().lower()
                member_type = {"student": Student, "faculty": Faculty, "librarian": Librarian}.get(kind)
                if member_type is None:
                    print("Invalid member type.")
                else:
                    library.register_member(member_type(member_id, name))
                    print("Member registered.")
            elif choice == "5":
                member = choose_member(library)
                if member:
                    print(library.issue_book(member, input("Book ID: ").strip()))
            elif choice == "6":
                member = choose_member(library)
                if member:
                    print(library.return_book(member, input("Book ID: ").strip()))
            elif choice == "7":
                member = choose_member(library)
                if isinstance(member, Librarian):
                    library.remove_book(member, input("Book ID: ").strip())
                    print("Book removed.")
            elif choice == "8":
                for member in library.members:
                    print(f"{member.member_id}: {member.name} ({type(member).__name__}) - {len(member)} borrowed")
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Please choose a valid option.")
        except (LibraryError, PermissionError, ValueError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    interactive_app()
