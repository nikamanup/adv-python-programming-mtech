# Comprehensive Python Projects Report

## 1. Introduction

This report documents three Python projects developed to demonstrate object-oriented programming, database programming, GUI development, data analysis, visualization, and machine learning.

The projects are:

1. Library Management System
2. Student Management System
3. Data Science and Machine Learning Pipeline

All projects are independent and can be executed separately.

---

## 2. Project 1: Library Management System

### Objective

To build a menu-driven library application that demonstrates important Python OOP concepts through books, members, borrowing, and returning operations.

### File

`library_project/library_management_system.py`

### Main Features

- List all books
- List only available books
- Add new books
- Register students, faculty members, and librarians
- Issue books
- Return books
- Remove books using librarian authorization
- Display members and their borrowed-book counts
- Handle invalid operations using custom exceptions

### OOP Concepts Demonstrated

| Concept | Implementation |
|---|---|
| Classes and objects | `Book`, `Member`, `Student`, `Faculty`, `Librarian`, and `Library` |
| Constructors | `__init__()` methods initialize object data |
| Data hiding | `Book.__available` is private and accessed through a property |
| Instance methods | `issue()`, `return_book()`, `add_book()`, and `issue_book()` |
| Special methods | `__str__()`, `__len__()`, `__iter__()`, and `__next__()` |
| Class variables | `Book.total_books` and member borrowing limits |
| Inheritance | `Student`, `Faculty`, and `Librarian` inherit from `Member` |
| Polymorphism | Each member type provides its own `borrowing_message()` |
| Type identification | `isinstance(member, Librarian)` and `type(member).__name__` |
| Custom exceptions | `LibraryError` and `BookUnavailableError` |
| Iterator | `LibraryIterator` traverses books manually |
| Generator | `available_books()` yields available books lazily |
| Decorator | `@librarian_only` protects book removal |

### How to Run

```bash
    python3 library_project/library_management_system.py
```

The application displays an interactive terminal menu. Sample records are loaded when the program starts.

---

## 3. Project 2: Student Management System

### Objective

To create a graphical student record application using Python, SQLite, and Tkinter. The system demonstrates SQL data manipulation, database connectivity, GUI components, and event handling.

### File

`student_project/student_management_system.py`

### Main Features

- Create a SQLite database automatically
- Add student records
- Display all students in a table
- Search by roll number, name, or course
- Select a student from the table
- Update the selected student
- Delete the selected student
- Clear the input form
- Validate required fields
- Prevent duplicate roll numbers
- Store data persistently in `students.db`

### SQL Operations Demonstrated

```sql
CREATE TABLE IF NOT EXISTS students (...);
INSERT INTO students (...);
SELECT * FROM students;
UPDATE students SET ... WHERE id = ?;
DELETE FROM students WHERE id = ?;
```

Parameterized queries are used with `?` placeholders to reduce SQL injection risk and correctly handle user input.

### GUI Components and Events

- `Tk` creates the application window.
- `Entry` widgets collect student details.
- `Button` widgets trigger add, update, delete, clear, and refresh events.
- `Treeview` displays records in tabular form.
- `Scrollbar` supports table navigation.
- `messagebox` displays validation and confirmation messages.
- `<KeyRelease>` updates search results dynamically.
- `<<TreeviewSelect>>` loads the selected student into the form.
- `WM_DELETE_WINDOW` closes the database connection safely.

### How to Run

```bash
    python3 student_project/student_management_system.py
```

The SQLite database file `students.db` is created automatically in the project directory.

---

## 4. Project 3: Data Science and Machine Learning Pipeline

### Objective

To create a reproducible end-to-end data science workflow covering data generation, numerical processing, analysis, visualization, interactive exploration, model training, and evaluation.

### File

`data_science_ml_project/data_science_ml_pipeline.py`

### Main Workflow

1. Generate a synthetic student-performance dataset.
2. Apply NumPy transformations and value clipping.
3. Analyze the dataset with Pandas.
4. Create static plots with Matplotlib.
5. Create statistical plots with Seaborn.
6. Create an interactive HTML chart with Plotly.
7. Split data into training and testing sets.
8. Scale features with `StandardScaler`.
9. Train a `RandomForestClassifier`.
10. Evaluate accuracy, classification report, and confusion matrix.

### Libraries Demonstrated

| Library | Usage |
|---|---|
| NumPy | Numerical transformations, clipping, and reproducible arrays |
| Pandas | DataFrames, summaries, filtering, and CSV export |
| Matplotlib | Scatter plot and confusion matrix output |
| Seaborn | Box plot, correlation heatmap, and styled statistical graphics |
| Plotly | Dynamic interactive student-performance visualization |
| Scikit-learn | Dataset generation, splitting, scaling, classification, and evaluation |

### Generated Output

The pipeline creates the `data_science_ml_project/ml_pipeline_output` directory containing:

- `student_performance.csv`
- `summary_statistics.csv`
- `matplotlib_scatter.png`
- `seaborn_boxplot.png`
- `seaborn_heatmap.png`
- `confusion_matrix.png`
- `interactive_student_plot.html` when Plotly is installed

### Installation and Execution

```bash
pip install -r requirements-ml-pipeline.txt
    pip install -r data_science_ml_project/requirements-ml-pipeline.txt
    python3 data_science_ml_project/data_science_ml_pipeline.py
```

The model prints accuracy and a classification report in the terminal.

---

## 5. Project Comparison

| Project | Primary Technology | Interface | Main Learning Outcome |
|---|---|---|---|
| Library Management System | Core Python OOP | Interactive CLI | Object-oriented design and Python language features |
| Student Management System | SQLite and Tkinter | Desktop GUI | SQL CRUD operations and event-driven programming |
| Data Science and ML Pipeline | NumPy, Pandas, Matplotlib, Seaborn, Plotly, Scikit-learn | Terminal plus generated files | Complete data analysis and machine learning workflow |

## 6. Testing and Verification

- The Library Management System was executed using its interactive menu.
- The Student Management System database layer was tested for insert, select, update, and delete operations.
- The Data Science and ML Pipeline was syntax-validated.
- The machine-learning pipeline requires the packages listed in `requirements-ml-pipeline.txt`.

## 7. Conclusion

These three projects demonstrate a broad range of Python development skills. The Library Management System focuses on reusable OOP design, the Student Management System applies Python to persistent database-backed GUI applications, and the Data Science and ML Pipeline demonstrates the complete process of preparing data, visualizing patterns, training a model, and evaluating results.

Together, they provide practical examples of software development, database management, graphical interfaces, data analysis, visualization, and machine learning.
