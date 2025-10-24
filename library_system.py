from models.book import Book

class LibrarySystem:
    def __init__(self):
        self.stack = []

    def menu(self):
        while True:
            print("\n--- Library System ---")
            print("1. Borrow Book")
            print("2. Return Book")
            print("3. View Borrowed Books")
            print("0. Back")
            choice = input("Enter choice: ")

            if choice == '1':
                self.borrow_book()
            elif choice == '2':
                self.return_book()
            elif choice == '3':
                self.view_books()
            elif choice == '0':
                break
            else:
                print("Invalid choice!")

    def borrow_book(self):
        isbn = input("Enter Book ISBN: ")
        title = input("Enter Book Title: ")
        self.stack.append(Book(isbn, title))
        print("✅ Book borrowed.")

    def return_book(self):
        if self.stack:
            book = self.stack.pop()
            print(f"📚 Returned: {book}")
        else:
            print("❌ No borrowed books.")

    def view_books(self):
        if not self.stack:
            print("No books borrowed.")
        else:
            print("📘 Borrowed Books:")
            for book in reversed(self.stack):
                print(book)
