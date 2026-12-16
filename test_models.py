"""Unit tests for the model classes."""

import unittest
from models import Record, Student, Course


class ModelTests(unittest.TestCase):
    def test_student_inherits_record(self):
        student = Student(1, "Arun", 20)
        self.assertIsInstance(student, Record)
        self.assertEqual(student.to_dict(), {"id": 1, "name": "Arun", "age": 20, "courses": []})

    def test_student_enroll_avoids_duplicates(self):
        student = Student(1, "Arun", 20)
        student.enroll(10)
        student.enroll(10)
        self.assertEqual(student.courses, [10])

    def test_course_add_student_avoids_duplicates(self):
        course = Course(10, "Python")
        course.add_student(1)
        course.add_student(1)
        self.assertEqual(course.students, [1])


if __name__ == "__main__":