from models.student import Student

class StudentRegistry:
    def __init__(self):
        self.students = {}

    def menu(self):
        while True:
            print("\n--- Student Registry ---")
            print("1. Register New Student")
            print("2. View All Students")
            print("3. Find Student by ID")
            print("4. Remove Student")
            print("0. Back to Main Menu")

            choice = input("Enter your choice: ")

            if choice == '1':
                self.register_student()
            elif choice == '2':
                self.view_all()
            elif choice == '3':
                self.find_student()
            elif choice == '4':
                self.remove_student()
            elif choice == '0':
                break
            else:
                print("Invalid choice!")

    def register_student(self):
        student_id = input("Enter Student ID: ")
        name = input("Enter Name: ")
        course = input("Enter Course: ")
        self.students[student_id] = Student(student_id, name, course)
        print("✅ Student registered successfully!")

    def view_all(self):
        if not self.students:
            print("No students found.")
            return
        for s in self.students.values():
            print(s)

    def find_student(self):
        student_id = input("Enter Student ID: ")
        student = self.students.get(student_id)
        print(student if student else "❌ Student not found!")

    def remove_student(self):
        student_id = input("Enter Student ID to remove: ")
        if student_id in self.students:
            del self.students[student_id]
            print("✅ Student removed successfully!")
        else:
            print("❌ Student not found!")
