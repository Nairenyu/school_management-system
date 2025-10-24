class PerformanceRecord:
    def __init__(self, student_id, marks):
        self.student_id = student_id
        self.marks = marks  # list of subject marks

    def average(self):
        return sum(self.marks) / len(self.marks)

    def __str__(self):
        return f"{self.student_id} | Marks: {self.marks} | Avg: {self.average():.2f}"
