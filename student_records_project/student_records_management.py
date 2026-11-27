"""Student Records Management System: I/O and Error Handling project.

Run from the workspace root:
    python3 student_records_project/student_records_management.py
"""

from pathlib import Path
import csv
import io
import shutil


DATA_DIR = Path(__file__).resolve().parent / "data"
RECORDS_FILE = DATA_DIR / "students.csv"
BACKUP_DIR = DATA_DIR / "backups"
FIELDS = ("roll_no", "name", "course", "email")


class StudentRecordError(Exception):
    """Base exception for student record errors."""


class InvalidRecordError(StudentRecordError):
    """Raised when a record has missing or invalid values."""


class RecordNotFoundError(StudentRecordError):
    """Raised when a requested roll number does not exist."""


class StudentFileStore:
    """File-based store demonstrating streams, modes, and file methods."""

    def __init__(self, file_path=RECORDS_FILE):
        self.file_path = Path(file_path)
        self.ensure_storage()

    def ensure_storage(self):
        # Directory handling: mkdir creates missing parent directories.
        self.file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.file_path.exists():
            # Access mode w creates a new file and writes its header.
            with self.file_path.open("w", newline="", encoding="utf-8") as file:
                csv.DictWriter(file, fieldnames=FIELDS).writeheader()

    def read_all(self):
        # Access mode r reads existing data; context manager closes the stream.
        try:
            with self.file_path.open("r", newline="", encoding="utf-8") as file:
                return list(csv.DictReader(file))
        except (FileNotFoundError, PermissionError, UnicodeError) as error:
            raise StudentRecordError(f"Could not read records: {error}") from error

    def add(self, record):
        self.validate(record)
        if any(row["roll_no"] == record["roll_no"] for row in self.read_all()):
            raise InvalidRecordError("Roll number already exists")
        # Access mode a appends without overwriting existing records.
        try:
            with self.file_path.open("a", newline="", encoding="utf-8") as file:
                csv.DictWriter(file, fieldnames=FIELDS).writerow(record)
        except OSError as error:
            raise StudentRecordError(f"Could not save record: {error}") from error

    def update(self, roll_no, updated_record):
        self.validate(updated_record)
        rows = self.read_all()
        found = False
        for row in rows:
            if row["roll_no"] == roll_no:
                row.update(updated_record)
                found = True
        if not found:
            raise RecordNotFoundError(f"Roll number {roll_no} was not found")
        self.write_all(rows)

    def delete(self, roll_no):
        rows = self.read_all()
        remaining = [row for row in rows if row["roll_no"] != roll_no]
        if len(rows) == len(remaining):
            raise RecordNotFoundError(f"Roll number {roll_no} was not found")
        self.write_all(remaining)

    def write_all(self, rows):
        # Access mode w rewrites the file after update/delete operations.
        with self.file_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(rows)

    @staticmethod
    def validate(record):
        if not all(record.get(field, "").strip() for field in FIELDS):
            raise InvalidRecordError("All fields are required")

    def create_backup(self):
        BACKUP_DIR.mkdir(parents=True, exist_ok=True)
        backup = BACKUP_DIR / "students_backup.csv"
        shutil.copy2(self.file_path, backup)
        return backup


def create_own_data_stream(records):
    """Create and read an in-memory text data stream using StringIO."""
    stream = io.StringIO()
    writer = csv.DictWriter(stream, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(records)
    stream.seek(0)  # Move the cursor before reading the stream.
    return stream.read()


def input_record():
    return {field: input(f"{field.replace('_', ' ').title()}: ").strip() for field in FIELDS}


def display_records(rows):
    print("\nStudent Records")
    if not rows:
        print("No records found.")
        return
    for row in rows:
        print(f"{row['roll_no']} | {row['name']} | {row['course']} | {row['email']}")


def main():
    store = StudentFileStore()
    while True:
        print("\n=== STUDENT RECORDS MANAGEMENT ===")
        print("1. Add record\n2. List records\n3. Update record\n4. Delete record")
        print("5. Create backup\n6. Demonstrate custom stream\n0. Exit")
        choice = input("Choose an option: ").strip()
        try:
            if choice == "1":
                store.add(input_record())
                print("Record saved successfully.")
            elif choice == "2":
                display_records(store.read_all())
            elif choice == "3":
                roll_no = input("Roll number to update: ").strip()
                store.update(roll_no, input_record())
                print("Record updated successfully.")
            elif choice == "4":
                store.delete(input("Roll number to delete: ").strip())
                print("Record deleted successfully.")
            elif choice == "5":
                print(f"Backup created: {store.create_backup()}")
            elif choice == "6":
                records = store.read_all()
                print("\nCustom StringIO stream:\n" + create_own_data_stream(records))
            elif choice == "0":
                print("Goodbye!")
                break
            else:
                print("Please choose a valid option.")
        except (InvalidRecordError, RecordNotFoundError) as error:
            print(f"Record error: {error}")
        except (ValueError, TypeError) as error:
            print(f"Input/runtime error: {error}")
        except StudentRecordError as error:
            print(f"I/O error: {error}")


if __name__ == "__main__":
    main()
