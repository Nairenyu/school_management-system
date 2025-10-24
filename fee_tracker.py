from models.fee_record import FeeRecord

class FeeTracker:
    def __init__(self):
        self.root = None

    def insert(self, node, student_id, amount):
        if node is None:
            return FeeRecord(student_id, amount)
        if student_id < node.student_id:
            node.left = self.insert(node.left, student_id, amount)
        else:
            node.right = self.insert(node.right, student_id, amount)
        return node

    def inorder(self, node):
        if node:
            self.inorder(node.left)
            print(node)
            self.inorder(node.right)

    def find(self, node, student_id):
        if node is None:
            return None
        if node.student_id == student_id:
            return node
        elif student_id < node.student_id:
            return self.find(node.left, student_id)
        else:
            return self.find(node.right, student_id)

    def menu(self):
        while True:
            print("\n--- Fee Tracker ---")
            print("1. Record Payment")
            print("2. View All Payments")
            print("3. Find Payment by Student ID")
            print("0. Back")
            choice = input("Enter choice: ")

            if choice == '1':
                sid = input("Enter Student ID: ")
                amt = float(input("Enter Amount: "))
                self.root = self.insert(self.root, sid, amt)
                print("✅ Payment recorded.")
            elif choice == '2':
                print("💰 All Fee Records:")
                self.inorder(self.root)
            elif choice == '3':
                sid = input("Enter Student ID: ")
                record = self.find(self.root, sid)
                print(record if record else "❌ No record found.")
            elif choice == '0':
                break
            else:
                print("Invalid choice!")
