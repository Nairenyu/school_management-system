class FeeRecord:
    def __init__(self, student_id, amount):
        self.student_id = student_id
        self.amount = amount
        self.left = None
        self.right = None

    def __str__(self):
        return f"Student: {self.student_id} | Amount: {self.amount}"
