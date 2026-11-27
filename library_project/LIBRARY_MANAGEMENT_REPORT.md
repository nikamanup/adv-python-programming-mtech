# Library Management System Report

## Objective

**Comprehensive OOPS Project: Library Management System**

Create a Library Management System using Python that demonstrates the following OOPS concepts:

- Classes and objects
- Constructors
- Data hiding
- Instance Methods
- Special Methods
- Class Variables
- Inheritance
- Polymorphism
- Type Identification
- Custom Exception Classes
- Iterators
- Generators
- Decorators

## Problem Statement

Manual library management makes it difficult to track book availability, member information, borrowing limits, and return operations accurately. A small library needs a simple system that can manage these activities, apply different rules for students and faculty members, and restrict administrative operations to librarians. The proposed solution is an interactive Python application that models these real-world entities using object-oriented programming.

## Project File

library_management_system.py

## Features

- List all books and available books
- Add books
- Register students, faculty members, and librarians
- Issue and return books
- Remove books with librarian authorization
- Display members and borrowing counts
- Handle invalid operations with custom exceptions

## High-Level Design Diagram

```mermaid
flowchart TD
    U[Library User] --> CLI[Interactive CLI Menu]
    CLI --> L[Library Service]
    L --> B[Book Management]
    L --> M[Member Management]
    L --> I[Issue and Return]
    L --> A[Librarian Authorization]
    M --> S[Student]
    M --> F[Faculty]
    M --> Lib[Librarian]
    L --> It[Iterator and Generator]
```

## Use-Case Diagram

```mermaid
flowchart LR
    Student[Student] --> Search[Search/List Books]
    Student --> Borrow[Issue Book]
    Student --> Return[Return Book]
    Faculty[Faculty] --> Search
    Faculty --> Borrow
    Faculty --> Return
    Librarian[Librarian] --> Add[Add Book]
    Librarian --> Register[Register Member]
    Librarian --> Remove[Remove Book]
```

## Class Diagram

```mermaid
classDiagram
    class Book
    class Member
    class Student
    class Faculty
    class Librarian
    class Library
    Member <|-- Student
    Member <|-- Faculty
    Member <|-- Librarian
    Library o-- Book
    Library o-- Member
    Member "1" o-- "*" Book : borrows
```

## Book-Issue Sequence

```mermaid
sequenceDiagram
    User->>Library: Select issue book
    Library->>Library: Find member and book
    Library->>Book: Check availability
    Book-->>Library: Available
    Library->>Book: Mark issued
    Library-->>User: Display borrowing message
```

## OOP Concepts Demonstrated

| Concept | Implementation |
|---|---|
| Classes and objects | Book, Member, Student, Faculty, Librarian, Library |
| Constructors | __init__ methods |
| Data hiding | Private Book availability attribute |
| Instance methods | Book, member, and library operations |
| Special methods | __str__, __len__, __iter__, __next__ |
| Class variables | Book.total_books and borrowing limits |
| Inheritance | Student, Faculty, and Librarian inherit from Member |
| Polymorphism | Member-specific borrowing_message methods |
| Type identification | isinstance and type |
| Custom exceptions | LibraryError and BookUnavailableError |
| Iterator and generator | LibraryIterator and available_books |
| Decorator | librarian_only authorization decorator |

## How to Run

From the workspace root, run:

    python3 library_project/library_management_system.py

The program opens an interactive terminal menu. Choose option 0 to exit.

## Output Screenshot

### Main Menu

![Library Management System menu](library_menu_screenshot.svg)

### Issue and Availability Flow

![Library book issue flow](library_issue_screenshot.svg)

### Members and Return Flow

![Library members and return flow](library_members_screenshot.svg)

## Conclusion

This project models a real-world library using encapsulation, inheritance, polymorphism, iterators, generators, exceptions, and decorators.
