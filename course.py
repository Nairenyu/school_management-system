class Course:
    def __init__(self, course_code, course_name, capacity):
        self.course_code = course_code
        self.course_name = course_name
        self.capacity = capacity
        self.students = []

    def add_student(self, student_id):
        if len(self.students) < self.capacity:
            self.students.append(student_id)
            return True
        return False

    def __str__(self):
        return f"{self.course_code} - {self.course_name} | Capacity: {self.capacity} | Enrolled: {len(self.students)}"
