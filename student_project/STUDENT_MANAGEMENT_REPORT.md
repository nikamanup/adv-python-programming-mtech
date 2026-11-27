# Student Management System Report

## Objective

**Comprehensive Project: Student Management System**

Create a Student Management System using Python that demonstrates the following concepts:

- SQL statements for data manipulation.
- Using SQLite Manager to work with a database.
- Using Python to work with a database.
- Creating a GUI that handles events and working with components.

## Problem Statement

Maintaining student records manually can lead to duplicate entries, lost information, slow searching, and errors during updates or deletion. An educational institution needs a simple application to store student details persistently and allow users to add, view, search, update, and delete records through a convenient interface. The proposed solution combines a Tkinter GUI with a SQLite database.

## Project File

student_management_system.py

## Features

- Create a SQLite database and students table automatically
- Add, display, search, update, and delete student records
- Clear the input form
- Validate required fields
- Prevent duplicate roll numbers
- Persist data in students.db

## High-Level Design Diagram

```mermaid
flowchart TD
    U[User] --> G[Tkinter GUI]
    G --> F[Form Components]
    G --> T[Treeview Table]
    G --> E[Event Handlers]
    E --> D[StudentDatabase]
    D --> SQL[Parameterized SQL]
    SQL --> DB[(students.db)]
    DB --> D
    D --> G
```

## Entity-Relationship Diagram

```mermaid
erDiagram
    STUDENTS {
        INTEGER id PK
        TEXT roll_no UK
        TEXT name
        TEXT course
        TEXT email
        TEXT phone
    }
```

## Student Record Workflow

```mermaid
sequenceDiagram
    User->>GUI: Enter student details
    User->>GUI: Click Add Student
    GUI->>GUI: Validate required fields
    GUI->>Database: Execute parameterized INSERT
    Database-->>GUI: Commit record
    GUI->>GUI: Refresh Treeview
    GUI-->>User: Show success status
```

## CRUD Activity Flow

```mermaid
flowchart TD
    Start([User action]) --> Action{Operation}
    Action -->|Add| Insert[INSERT student]
    Action -->|Search| Select[SELECT matching students]
    Action -->|Update| Update[UPDATE selected student]
    Action -->|Delete| Delete[DELETE selected student]
    Insert --> Refresh[Refresh Treeview]
    Select --> Refresh
    Update --> Refresh
    Delete --> Refresh
```

## SQL Operations

The project demonstrates CREATE TABLE, INSERT, SELECT, UPDATE, and DELETE statements. Parameterized queries use placeholders to safely pass user input.

The database can also be opened in SQLite Manager to inspect the students table, view records, execute SQL statements manually, and verify changes made through the Python application.

## GUI Components and Events

- Tk creates the main application window.
- Entry widgets collect student information.
- Button widgets trigger CRUD operations.
- Treeview displays records in a table.
- Scrollbar supports table navigation.
- messagebox displays validation and confirmation messages.
- KeyRelease updates search results dynamically.
- TreeviewSelect loads a selected record into the form.
- WM_DELETE_WINDOW closes the database connection safely.

## How to Run

From the workspace root, run:

    python3 student_project/student_management_system.py

The program opens the Tkinter GUI. The SQLite database is created automatically.

The students.db SQLite database is created automatically.

## Output Screenshot

![Student Management System output](Student_Management_System.png)

## Conclusion

This project combines SQL CRUD operations with Tkinter event-driven programming to create a persistent, user-friendly desktop application.
