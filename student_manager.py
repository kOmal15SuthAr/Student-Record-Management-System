"""Student Record Management System - Codomax Module 02."""
import csv
import json
from pathlib import Path

HERE = Path(__file__).parent
JSON_FILE = HERE / "students.json"
CSV_FILE = HERE / "students.csv"

def load_students():
    """Load records from JSON."""
    try:
        if not JSON_FILE.exists():
            return []
        with JSON_FILE.open(encoding="utf-8") as f:
            records = json.load(f)
            return records if isinstance(records, list) else []
    except (json.JSONDecodeError, OSError) as error:
        print("Could not load records:", error)
        return []
    finally:
        pass

def save_students(students):
    """Save records to JSON."""
    try:
        with JSON_FILE.open("w", encoding="utf-8") as f:
            json.dump(students, f, indent=4)
        return True
    except OSError as error:
        print("Could not save records:", error)
        return False
    finally:
        pass

def get_age():
    while True:
        try:
            age = int(input("Age: "))
            if 1 <= age <= 100:
                return age
            print("Age must be between 1 and 100.")
        except ValueError:
            print("Enter age as a whole number.")

def add_student(students):
    sid = input("Student ID: ").strip()
    if not sid or any(s["id"] == sid for s in students):
        print("ID is empty or already exists.")
        return
    name = input("Name: ").strip()
    course = input("Course: ").strip()
    if not name or not course:
        print("Name and course are required.")
        return
    students.append({"id": sid, "name": name, "age": get_age(), "course": course})
    if save_students(students):
        print("Student added.")

def view_students(students):
    if not students:
        print("No records found.")
        return
    print("\n{:<12} {:<22} {:<8} {}".format("ID", "Name", "Age", "Course"))
    print("-" * 60)
    for s in students:
        print("{:<12} {:<22} {:<8} {}".format(s["id"], s["name"], s["age"], s["course"]))

def search_student(students):
    sid = input("Student ID to search: ").strip()
    found = next((s for s in students if s["id"] == sid), None)
    print(found if found else "Student not found.")

def update_student(students):
    sid = input("Student ID to update: ").strip()
    student = next((s for s in students if s["id"] == sid), None)
    if student is None:
        print("Student not found.")
        return
    print("Press Enter to keep the current value.")
    name = input(f"Name [{student['name']}]: ").strip()
    course = input(f"Course [{student['course']}]: ").strip()
    age = input(f"Age [{student['age']}]: ").strip()
    if name:
        student["name"] = name
    if course:
        student["course"] = course
    if age:
        try:
            value = int(age)
            if 1 <= value <= 100:
                student["age"] = value
            else:
                print("Invalid age; old age retained.")
        except ValueError:
            print("Invalid age; old age retained.")
    if save_students(students):
        print("Student updated.")

def delete_student(students):
    sid = input("Student ID to delete: ").strip()
    remaining = [s for s in students if s["id"] != sid]
    if len(remaining) == len(students):
        print("Student not found.")
        return
    students[:] = remaining
    if save_students(students):
        print("Student deleted.")

def export_csv(students):
    try:
        with CSV_FILE.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["id", "name", "age", "course"])
            writer.writeheader()
            writer.writerows(students)
        print("Records exported to students.csv.")
    except OSError as error:
        print("CSV export failed:", error)
    finally:
        pass

def sort_by_name(students):
    """Lambda function example."""
    view_students(sorted(students, key=lambda s: s["name"].lower()))

def filter_by_course(students):
    """List comprehension example."""
    course = input("Course to find: ").strip().lower()
    matches = [s for s in students if s["course"].lower() == course]
    view_students(matches)

def main():
    students = load_students()
    while True:
        print("\n=== STUDENT RECORD MANAGEMENT SYSTEM ===")
        print("1 Add  2 View  3 Search  4 Update  5 Delete")
        print("6 Export CSV  7 Sort by name  8 Filter by course  9 Exit")
        try:
            choice = input("Choose 1-9: ").strip()
            actions = {
                "1": lambda: add_student(students),
                "2": lambda: view_students(students),
                "3": lambda: search_student(students),
                "4": lambda: update_student(students),
                "5": lambda: delete_student(students),
                "6": lambda: export_csv(students),
                "7": lambda: sort_by_name(students),
                "8": lambda: filter_by_course(students),
            }
            if choice == "9":
                print("Goodbye!")
                break
            action = actions.get(choice)
            if action:
                action()
            else:
                print("Invalid choice.")
        except (EOFError, KeyboardInterrupt):
            print("\nProgram stopped safely.")
            break
        except Exception as error:
            print("Unexpected error:", error)

if __name__ == "__main__":
    main()
