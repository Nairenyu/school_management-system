from collections import deque
from models.course import Course

class CourseScheduler:
    def __init__(self):
        self.queue = deque()
        self.courses = {
            "CSC101": Course("CSC101", "Intro to Programming", 3),
            "MAT201": Course("MAT201", "Discrete Mathematics", 2),
            "ENG105": Course("ENG105", "Communication Skills", 2)
        }

    def menu(self):
        while True:
            print("\n--- Course Scheduler ---")
            print("1. Enqueue Student for Course")
            print("2. Allocate Students")
            print("3. View Courses")
            print("0. Back")
            choice = input("Enter choice: ")

            if choice == '1':
                self.enqueue_student()
            elif choice == '2':
                self.allocate_students()
            elif choice == '3':
                self.view_courses()
            elif choice == '0':
                break
            else:
                print("Invalid choice!")

    def enqueue_student(self):
        student_id = input("Enter Student ID: ")
        course_code = input("Enter Course Code: ").upper()
        if course_code in self.courses:
            self.queue.append((student_id, course_code))
            print(f"✅ Student {student_id} added to {course_code} queue.")
        else:
            print("❌ Invalid course code!")

    def allocate_students(self):
        while self.queue:
            student_id, course_code = self.queue.popleft()
            course = self.courses[course_code]
            if course.add_student(student_id):
                print(f"✅ {student_id} allocated to {course_code}")
            else:
                print(f"⚠️ {course_code} is full. {student_id} could not be enrolled.")
        print("✅ Allocation complete.")

    def view_courses(self):
        for c in self.courses.values():
            print(c)
