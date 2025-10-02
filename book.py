# Parent class
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.__is_checked_out = False   # private attribute (encapsulation)

    def display_info(self):
        print(f"'{self.title}' by {self.author}")

    def checkout(self):
        if not self.__is_checked_out:
            self.__is_checked_out = True
            print(f"You checked out '{self.title}'")
        else:
            print(f"'{self.title}' is already checked out.")

    def return_book(self):
        if self.__is_checked_out:
            self.__is_checked_out = False
            print(f"'{self.title}' has been returned.")
        else:
            print(f"'{self.title}' was not checked out.")

    def is_available(self):
        return not self.__is_checked_out   # controlled access


# Child class (inherits from Book)
class EBook(Book):
    def __init__(self, title, author, file_size):
        super().__init__(title, author)   # call parent constructor
        self.file_size = file_size

    # Polymorphism: override method
    def display_info(self):
        print(f"'{self.title}' by {self.author} [E-Book, {self.file_size}MB]")

        
book1 = Book("The Alchemist", "Paulo Coelho")
ebook1 = EBook("Python 101", "John Doe", 5)

book1.display_info()   # 'The Alchemist' by Paulo Coelho
book1.checkout()       # Marks it as checked out
print("Available?", book1.is_available())  # False
book1.return_book()    # Marks it as returned

ebook1.display_info()  # 'Python 101' by John Doe [E-Book, 5MB]

