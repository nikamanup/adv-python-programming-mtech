# Comprehensive I/O and Error Handling Project: Student Records Management System

## Problem Statement

Student records need to be stored safely, updated efficiently, and recovered when necessary. A file-based application must handle different file access modes, data streams, missing files, invalid input, runtime failures, and directory creation without crashing.

## Objective

Create a Student Records Management System using Python that demonstrates the following I/O and error handling concepts:

- Introduction to input/output
- Data streams
- Creating your own data streams
- Access modes
- Writing data to a file
- Reading data from a file
- Additional file methods
- Handling I/O exceptions
- Errors and runtime errors
- The exception model
- Exception hierarchy
- Handling multiple exceptions
- Working with directories

## Implementation

The application stores records in `data/students.csv` and provides an interactive CLI for adding, listing, updating, deleting, and backing up records.

## High-Level Design Diagram

```mermaid
flowchart TD
    U[User] --> CLI[Interactive CLI]
    CLI --> S[StudentFileStore]
    S --> CSV[(students.csv)]
    S --> B[Backup Directory]
    S --> E[Exception Handler]
    S --> IO[File Streams and StringIO]
```

## Record Management Workflow

```mermaid
flowchart LR
    Input[User input] --> Validate[Validate record]
    Validate -->|Valid| Operation{CRUD operation}
    Validate -->|Invalid| Error[Custom error message]
    Operation --> Add[Append record]
    Operation --> View[Read records]
    Operation --> Update[Rewrite file]
    Operation --> Delete[Rewrite remaining records]
    Add --> CSV[(students.csv)]
    View --> CSV
    Update --> CSV
    Delete --> CSV
```

## Exception-Handling Flow

```mermaid
sequenceDiagram
    User->>CLI: Enter record or command
    CLI->>StudentFileStore: Perform file operation
    StudentFileStore-->>CLI: Success or exception
    CLI->>CLI: Handle specific and general exceptions
    CLI-->>User: Result or clear error message
```

## Output Screenshots

### Interactive Menu and Records

![Student Records Management menu](student_records_menu_screenshot.svg)

### Validation and Error Handling

![Student Records error handling](student_records_error_screenshot.svg)

| Concept | Demonstration |
|---|---|
| Data streams | CSV file objects and `StringIO` |
| Custom data stream | `create_own_data_stream()` |
| Access modes | `r`, `w`, and `a` |
| Writing and reading | CSV writer and `csv.DictReader` |
| File methods | `exists()`, `open()`, `read()`, `seek()`, and context managers |
| I/O exceptions | `FileNotFoundError`, `PermissionError`, `UnicodeError`, and `OSError` |
| Exception model | `try`, `except`, `raise`, and exception chaining |
| Exception hierarchy | `StudentRecordError` with specialized subclasses |
| Multiple exceptions | Grouped exception handling in the CLI |
| Directories | `Path.mkdir()` and backup directory creation |

## How to Run

From the workspace root:

    python3 student_records_project/student_records_management.py

The program creates its `data` and `data/backups` directories automatically.

## Menu Options

1. Add record
2. List records
3. Update record
4. Delete record
5. Create backup
6. Demonstrate custom stream
0. Exit

## Conclusion

This project demonstrates practical file handling and robust exception management in Python. It uses CSV persistence, in-memory streams, custom exceptions, directory operations, and a user-friendly terminal workflow.
