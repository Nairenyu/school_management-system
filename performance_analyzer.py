from models.performance_record import PerformanceRecord

class PerformanceAnalyzer:
    def __init__(self):
        self.records = {}

    def menu(self):
        while True:
            print("\n--- Performance Analyzer ---")
            print("1. Add Record")
            print("2. View All")
            print("3. Show Top Performer")
            print("0. Back")
            choice = input("Enter choice: ")

            if choice == '1':
                self.add_record()
            elif choice == '2':
                self.view_all()
            elif choice == '3':
                self.top_performer()
            elif choice == '0':
                break
            else:
                print("Invalid choice!")

    def add_record(self):
        student_id = input("Enter Student ID: ")
        marks = list(map(float, input("Enter marks (comma separated): ").split(',')))
        self.records[student_id] = PerformanceRecord(student_id, marks)
        print("✅ Record added.")

    def view_all(self):
        for record in self.records.values():
            print(record)

    def top_performer(self):
        if not self.records:
            print("No records found.")
            return
        top = max(self.records.values(), key=lambda r: r.average())
        print(f"🏆 Top Performer: {top}")
