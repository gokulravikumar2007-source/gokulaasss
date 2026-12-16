"""Menu-driven Student Records Manager application."""

from models import Student, Course
from storage import load_data, save_data


def next_id(records):
    """Return the next available integer ID."""
    return max((int(record["id"]) for record in records), default=0) + 1


def read_int(prompt, minimum=None):
    """Read and validate an integer from the user."""
    while True:
        try:
            value = int(input(prompt))
            if minimum is not None and value < minimum:
                print(f"Please enter a number greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def add_student(data):
    name = input("Student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return
    age = read_int("Age: ", 1)
    student = Student(next_id(data["students"]), name, age)
    data["students"].append(student.to_dict())
    save_data(data)
    print(f"Student added successfully. Student ID: {student.id}")


def list_students(data):
    if not data["students"]:
        print("No student records found.")
        return
    print("\n--- Student Records ---")
    for item in data["students"]:
        student = Student(item["id"], item["name"], item["age"], item.get("courses", []))
        print(f"ID: {student.id} | Name: {student.name} | Age: {student.age} | Courses: {student.courses}")


def search_student(data):
    query = input("Enter student ID or name: ").strip().lower()
    matches = [
        s for s in data["students"]
        if query == str(s["id"]) or query in s["name"].lower()
    ]
    if not matches:
        print("No matching student found.")
        return
    for s in matches:
        print(f"ID: {s['id']} | Name: {s['name']} | Age: {s['age']} | Courses: {s.get('courses', [])}")


def update_student(data):
    student_id = read_int("Enter student ID to update: ", 1)
    student = next((s for s in data["students"] if int(s["id"]) == student_id), None)
    if student is None:
        print("Student not found.")
        return
    new_name = input(f"New name [{student['name']}]: ").strip()
    new_age = input(f"New age [{student['age']}]: ").strip()
    if new_name:
        student["name"] = new_name
    if new_age:
        try:
            age = int(new_age)
            if age < 1:
                raise ValueError
            student["age"] = age
        except ValueError:
            print("Invalid age. Existing age was kept.")
    save_data(data)
    print("Student updated successfully.")


def delete_student(data):
    student_id = read_int("Enter student ID to delete: ", 1)
    student = next((s for s in data["students"] if int(s["id"]) == student_id), None)
    if student is None:
        print("Student not found.")
        return
    data["students"].remove(student)
    for course in data["courses"]:
        course["students"] = [sid for sid in course.get("students", []) if int(sid) != student_id]
    save_data(data)
    print("Student deleted successfully.")


def add_course(data):
    name = input("Course name: ").strip()
    if not name:
        print("Course name cannot be empty.")
        return
    course = Course(next_id(data["courses"]), name)
    data["courses"].append(course.to_dict())
    save_data(data)
    print(f"Course added successfully. Course ID: {course.id}")


def enroll_student(data):
    student_id = read_int("Student ID: ", 1)
    course_id = read_int("Course ID: ", 1)
    student_data = next((s for s in data["students"] if int(s["id"]) == student_id), None)
    course_data = next((c for c in data["courses"] if int(c["id"]) == course_id), None)
    if student_data is None:
        print("Student not found.")
        return
    if course_data is None:
        print("Course not found.")
        return
    student = Student(student_data["id"], student_data["name"], student_data["age"], student_data.get("courses", []))
    course = Course(course_data["id"], course_data["name"], course_data.get("students", []))
    student.enroll(course.id)
    course.add_student(student.id)
    student_data["courses"] = student.courses
    course_data["students"] = course.students
    save_data(data)
    print(f"{student.name} enrolled in {course.name} successfully.")


def list_courses(data):
    if not data["courses"]:
        print("No courses found.")
        return
    print("\n--- Course Records ---")
    for item in data["courses"]:
        course = Course(item["id"], item["name"], item.get("students", []))
        print(f"ID: {course.id} | Course: {course.name} | Enrolled Student IDs: {course.students}")


def main():
    data = load_data()
    actions = {
        "1": add_student,
        "2": list_students,
        "3": search_student,
        "4": update_student,
        "5": delete_student,
        "6": add_course,
        "7": enroll_student,
        "8": list_courses,
    }
    while True:
        print("\n====== STUDENT RECORDS MANAGER ======")
        print("1. Add Student")
        print("2. List Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Add Course")
        print("7. Enroll Student in Course")
        print("8. List Courses")
        print("0. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "0":
            save_data(data)
            print("Thank you. Data saved. Goodbye!")
            break
        action = actions.get(choice)
        if action is None:
            print("Invalid choice. Please select 0 to 8.")
            continue
        try:
            action(data)
        except (KeyError, TypeError, ValueError) as error:
            print(f"Operation could not be completed: {error}")


if __name__ == "__main__":
    main()