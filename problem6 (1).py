class Library:
    def __init__(self, book_name, author, available=True):
        self.book_name = book_name
        self.author = author
        self.available = available

    def checkout(self):
        if self.available:
            self.available = False
            print(self.book_name)
        else:
            print(self.book_name)

    def return_book(self):
        self.available = True
        print(self.book_name)

    def display(self):
        if self.available == True:
            status = "Available"
        else:
            status = "Not Available"

        print(self.book_name)
        print(self.author)
        print(status)



book1 = Library("Python Basics", "ABC")
book2 = Library("Data Structures", "XYZ", False)

book1.display()
book2.display()

book1.checkout()
book1.display()

book1.return_book()
book1.display()