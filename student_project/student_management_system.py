"""Interactive Student Management System using SQLite and Tkinter."""

import sqlite3
import tkinter as tk
from tkinter import messagebox, ttk

DATABASE_FILE = "students.db"


class StudentDatabase:
    """Database layer demonstrating SQL CREATE, INSERT, SELECT, UPDATE and DELETE."""

    def __init__(self, database_file=DATABASE_FILE):
        self.connection = sqlite3.connect(database_file)
        self.connection.row_factory = sqlite3.Row
        self.connection.execute(
            """CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                roll_no TEXT NOT NULL UNIQUE, name TEXT NOT NULL,
                course TEXT NOT NULL, email TEXT NOT NULL, phone TEXT NOT NULL
            )"""
        )
        self.connection.commit()

    def add_student(self, values):
        self.connection.execute(
            "INSERT INTO students (roll_no, name, course, email, phone) VALUES (?, ?, ?, ?, ?)", values
        )
        self.connection.commit()

    def get_students(self, search=""):
        if search:
            pattern = f"%{search}%"
            cursor = self.connection.execute(
                """SELECT * FROM students
                   WHERE roll_no LIKE ? OR name LIKE ? OR course LIKE ?
                   ORDER BY id DESC""", (pattern, pattern, pattern)
            )
        else:
            cursor = self.connection.execute("SELECT * FROM students ORDER BY id DESC")
        return cursor.fetchall()

    def update_student(self, student_id, values):
        self.connection.execute(
            """UPDATE students SET roll_no=?, name=?, course=?, email=?, phone=? WHERE id=?""",
            (*values, student_id),
        )
        self.connection.commit()

    def delete_student(self, student_id):
        self.connection.execute("DELETE FROM students WHERE id=?", (student_id,))
        self.connection.commit()

    def close(self):
        self.connection.close()


class StudentManagementApp(tk.Tk):
    """GUI with form components and event handlers for all CRUD operations."""

    FIELDS = ("roll_no", "name", "course", "email", "phone")

    def __init__(self):
        super().__init__()
        self.title("Student Management System")
        self.geometry("900x570")
        self.minsize(780, 500)
        self.database = StudentDatabase()
        self.selected_id = None
        self.build_gui()
        self.load_students()
        self.protocol("WM_DELETE_WINDOW", self.close_application)

    def build_gui(self):
        ttk.Label(self, text="Student Management System", font=("Arial", 20, "bold")).pack(pady=15)
        form = ttk.LabelFrame(self, text="Student Details", padding=12)
        form.pack(fill="x", padx=18)
        self.entries = {}
        labels = ("Roll No", "Name", "Course", "Email", "Phone")
        for column, (key, label) in enumerate(zip(self.FIELDS, labels)):
            ttk.Label(form, text=label).grid(row=0, column=column, padx=5, sticky="w")
            entry = ttk.Entry(form, width=19)
            entry.grid(row=1, column=column, padx=5, pady=5)
            self.entries[key] = entry
        button_bar = ttk.Frame(form)
        button_bar.grid(row=2, column=0, columnspan=5, pady=8)
        ttk.Button(button_bar, text="Add Student", command=self.add_student).pack(side="left", padx=4)
        ttk.Button(button_bar, text="Update Selected", command=self.update_student).pack(side="left", padx=4)
        ttk.Button(button_bar, text="Delete Selected", command=self.delete_student).pack(side="left", padx=4)
        ttk.Button(button_bar, text="Clear Form", command=self.clear_form).pack(side="left", padx=4)

        search_bar = ttk.Frame(self)
        search_bar.pack(fill="x", padx=18, pady=12)
        ttk.Label(search_bar, text="Search:").pack(side="left")
        self.search_entry = ttk.Entry(search_bar, width=35)
        self.search_entry.pack(side="left", padx=8)
        self.search_entry.bind("<KeyRelease>", lambda event: self.load_students())
        ttk.Button(search_bar, text="Refresh", command=self.load_students).pack(side="left")

        table_frame = ttk.Frame(self)
        table_frame.pack(fill="both", expand=True, padx=18)
        columns = ("id", *self.FIELDS)
        self.table = ttk.Treeview(table_frame, columns=columns, show="headings", selectmode="browse")
        headings = ("ID", "Roll No", "Name", "Course", "Email", "Phone")
        widths = (45, 90, 150, 130, 200, 120)
        for column, heading, width in zip(columns, headings, widths):
            self.table.heading(column, text=heading)
            self.table.column(column, width=width, anchor="center")
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scrollbar.set)
        self.table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.table.bind("<<TreeviewSelect>>", self.select_student)
        self.status = ttk.Label(self, text="Ready", relief="sunken", anchor="w")
        self.status.pack(fill="x", side="bottom")

    def form_values(self):
        values = tuple(self.entries[key].get().strip() for key in self.FIELDS)
        if not all(values):
            raise ValueError("All student fields are required.")
        return values

    def add_student(self):
        try:
            self.database.add_student(self.form_values())
        except ValueError as error:
            messagebox.showwarning("Validation", str(error)); return
        except sqlite3.IntegrityError:
            messagebox.showerror("Database Error", "Roll number must be unique."); return
        self.clear_form(); self.load_students(); self.status.config(text="Student added successfully")

    def update_student(self):
        if self.selected_id is None:
            messagebox.showwarning("Selection", "Select a student to update."); return
        try:
            self.database.update_student(self.selected_id, self.form_values())
        except ValueError as error:
            messagebox.showwarning("Validation", str(error)); return
        except sqlite3.IntegrityError:
            messagebox.showerror("Database Error", "Roll number must be unique."); return
        self.clear_form(); self.load_students(); self.status.config(text="Student updated successfully")

    def delete_student(self):
        if self.selected_id is None:
            messagebox.showwarning("Selection", "Select a student to delete."); return
        if messagebox.askyesno("Confirm Delete", "Delete the selected student?"):
            self.database.delete_student(self.selected_id)
            self.clear_form(); self.load_students(); self.status.config(text="Student deleted successfully")

    def load_students(self):
        if not hasattr(self, "table"):
            return
        for item in self.table.get_children():
            self.table.delete(item)
        search = self.search_entry.get().strip() if hasattr(self, "search_entry") else ""
        for student in self.database.get_students(search):
            self.table.insert("", "end", values=tuple(student))

    def select_student(self, event=None):
        selected = self.table.selection()
        if not selected:
            return
        values = self.table.item(selected[0], "values")
        self.selected_id = int(values[0])
        for key, value in zip(self.FIELDS, values[1:]):
            self.entries[key].delete(0, tk.END); self.entries[key].insert(0, value)
        self.status.config(text=f"Selected student ID {self.selected_id}")

    def clear_form(self):
        self.selected_id = None
        for entry in self.entries.values():
            entry.delete(0, tk.END)
        if hasattr(self, "table"):
            self.table.selection_remove(self.table.selection())

    def close_application(self):
        self.database.close(); self.destroy()


if __name__ == "__main__":
    app = StudentManagementApp()
    app.mainloop()
