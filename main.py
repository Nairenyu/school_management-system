from services.student_registry import StudentRegistry
from services.course_scheduler import CourseScheduler
from services.fee_tracker import FeeTracker
from services.library_system import LibrarySystem
from services.performance_analyzer import PerformanceAnalyzer

def main():
    student_registry = StudentRegistry()
    course_scheduler = CourseScheduler()
    fee_tracker = FeeTracker()
    library_system = LibrarySystem()
    performance_analyzer = PerformanceAnalyzer()

    while True:
        print("\n=== Meru University School Management System ===")
        print("1. Student Registry")
        print("2. Course Scheduling")
        print("3. Fee Tracking")
        print("4. Library System")
        print("5. Performance Analytics")
        print("0. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            student_registry.menu()
        elif choice == '2':
            course_scheduler.menu()
        elif choice == '3':
            fee_tracker.menu()
        elif choice == '4':
            library_system.menu()
        elif choice == '5':
            performance_analyzer.menu()
        elif choice == '0':
            print("Exiting system...")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
