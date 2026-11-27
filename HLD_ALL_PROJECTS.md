# High-Level Design (HLD)
# Python Academic Projects

## 1. Document Overview

This document describes the high-level architecture of three independent Python projects:

1. Library Management System
2. Student Management System
3. Data Science and Machine Learning Pipeline

Each project has a separate entry point and can be executed independently.

---

## 2. Library Management System

### 2.1 Objective

Provide a menu-driven system for managing books, members, borrowing, returning, and librarian-only operations.

### 2.2 Architecture

```text
User
  |
  v
Interactive CLI Menu
  |
  v
Library Service Layer
  |-- Book management
  |-- Member management
  |-- Issue and return operations
  |-- Librarian authorization decorator
  |
  v
Domain Model
  |-- Book
  |-- Member
      |-- Student
      |-- Faculty
      |-- Librarian
```

### 2.3 Main Components

| Component | Responsibility |
|---|---|
| `Book` | Stores book details and protected availability status |
| `Member` | Stores member information and borrowed books |
| `Student` | Student-specific borrowing behavior |
| `Faculty` | Faculty-specific borrowing limit and behavior |
| `Librarian` | Authorized library administration behavior |
| `Library` | Coordinates books, members, issuing, returning, and removal |
| `LibraryIterator` | Iterates through books |
| `available_books()` | Lazily yields available books |
| `librarian_only` | Restricts administrative operations |

### 2.4 Main Data Flow

```text
Select menu option
       |
Read user input
       |
Find book/member object
       |
Validate availability or permission
       |
Update object state
       |
Display result or custom error
```

### 2.5 Error Handling

- Missing book: `LibraryError`
- Already issued book: `BookUnavailableError`
- Invalid librarian operation: `PermissionError`
- Invalid member or borrowing limit: `LibraryError`

### 2.6 Entry Point

```text
library_project/library_management_system.py
```

---

## 3. Student Management System

### 3.1 Objective

Provide a graphical application for creating, viewing, searching, updating, and deleting student records using SQLite.

### 3.2 Architecture

```text
User
  |
  v
Tkinter GUI
  |-- Entry fields
  |-- Buttons
  |-- Search box
  |-- Treeview table
  |
  v
StudentManagementApp
  |
  v
StudentDatabase
  |
  v
SQLite Database: students.db
  |
  v
students table
```

### 3.3 Main Components

| Component | Responsibility |
|---|---|
| `StudentManagementApp` | Builds the GUI and handles user events |
| Form entries | Collect roll number, name, course, email, and phone |
| Add operation | Inserts a new student record |
| Update operation | Updates the selected record |
| Delete operation | Deletes the selected record |
| Search operation | Filters records using roll number, name, or course |
| `Treeview` | Displays database records |
| `StudentDatabase` | Encapsulates SQLite connection and SQL operations |

### 3.4 Database Design

```text
students
------------------------------------------------
id          INTEGER PRIMARY KEY AUTOINCREMENT
roll_no     TEXT NOT NULL UNIQUE
name        TEXT NOT NULL
course      TEXT NOT NULL
email       TEXT NOT NULL
phone       TEXT NOT NULL
```

### 3.5 Event Flow

```text
User clicks Add Student
       |
Read form values
       |
Validate required fields
       |
Execute parameterized INSERT
       |
Commit transaction
       |
Refresh Treeview and show status
```

The update and delete flows follow the same pattern, using the selected record ID.

### 3.6 Security and Reliability

- Parameterized SQL queries are used instead of string concatenation.
- Roll numbers are unique.
- Required fields are validated before database operations.
- The database connection is closed when the window exits.

### 3.7 Entry Point

```text
student_project/student_management_system.py
```

---

## 4. Data Science and Machine Learning Pipeline

### 4.1 Objective

Build a reproducible pipeline that generates data, analyzes it, visualizes patterns, trains a classifier, and evaluates the model.

### 4.2 Architecture

```text
Data Generation
      |
      v
NumPy Transformation
      |
      v
Pandas DataFrame
      |
      +--> CSV export
      +--> Summary statistics
      +--> Matplotlib plots
      +--> Seaborn plots
      +--> Plotly interactive HTML
      |
      v
Train/Test Split
      |
      v
StandardScaler
      |
      v
RandomForestClassifier
      |
      v
Predictions and Evaluation
      |
      +--> Accuracy
      +--> Classification report
      +--> Confusion matrix
```

### 4.3 Main Components

| Component | Responsibility |
|---|---|
| `create_dataset()` | Generates reproducible synthetic data |
| `analyze_data()` | Displays and exports Pandas summaries |
| `create_static_plots()` | Creates Matplotlib and Seaborn charts |
| `create_interactive_plot()` | Creates the Plotly HTML visualization |
| `train_model()` | Trains and evaluates the scikit-learn pipeline |
| `main()` | Coordinates the complete workflow |

### 4.4 Input and Output

Input features:

- Study hours
- Attendance
- Assignment score
- Sleep hours

Target:

- `passed`: 0 or 1

Outputs:

- `student_performance.csv`
- `summary_statistics.csv`
- Static PNG plots
- Interactive Plotly HTML plot
- Model accuracy and classification report
- Confusion matrix

### 4.5 Model Flow

```text
Raw features
     |
     v
Train/test split with stratification
     |
     v
Feature scaling
     |
     v
Random forest training
     |
     v
Test predictions
     |
     v
Accuracy, report, and confusion matrix
```

### 4.6 Reproducibility

- Fixed random states are used for dataset generation and model training.
- The same input generation process produces repeatable results.
- All generated artifacts are stored in `data_science_ml_project/ml_pipeline_output`.

### 4.7 Entry Point

```text
data_science_ml_project/data_science_ml_pipeline.py
```

Run with automatic plot opening:

```bash
python3 data_science_ml_project/data_science_ml_pipeline.py --show
```

---

## 5. Cross-Project Summary

| Project | Interface | Storage | Primary Design |
|---|---|---|---|
| Library Management System | Terminal CLI | In-memory objects | OOP domain model |
| Student Management System | Tkinter GUI | SQLite | Event-driven CRUD application |
| ML Pipeline | Terminal and generated artifacts | CSV, PNG, HTML | Sequential data-processing pipeline |

## 6. Non-Functional Considerations

- Maintainability: responsibilities are divided into classes and functions.
- Usability: the library uses a guided menu, while the student system uses GUI controls.
- Reliability: validation and exception handling protect common operations.
- Reproducibility: the ML pipeline uses fixed random states.
- Portability: projects use standard Python modules plus documented third-party dependencies.
- Extensibility: persistent storage, authentication, APIs, and richer reporting can be added later.

## 7. Future Enhancements

- Add persistent storage to the Library Management System.
- Add login and role-based authentication.
- Add CSV import/export to the Student Management System.
- Add unit tests and automated validation.
- Add model comparison and hyperparameter tuning to the ML pipeline.
- Add a web dashboard for interactive analytics.
