class Book:
    def __init__(self, isbn, title):
        self.isbn = isbn
        self.title = title

    def __str__(self):
        return f"{self.isbn} - {self.title}"
