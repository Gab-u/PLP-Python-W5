#creating a class for items in a library
class LibraryItem:
    def __init__(self, title, author):
        self.__title = title
        self.__author = author
        self.__is_available = True
    
    # method to borrow item
    def borrow_item(self):
        if self.__is_available:
            self.__is_available = False
            return (f"You have borrowed {self.__title} by {self.__author}.")
        else:
            return (f"{self.__title} by {self.__author} is already borrowed")
        
    # method to return item
    def return_item(self):
        if self.__is_available:
            return (f"{self.__title} by {self.__author} is not borrowed.")
        else:
            self.__is_available = True
            return (f"You have returned {self.__title} by {self.__author}.")
    
    #method to get info (Polymorphism)
    def get_info(self):
        return (f"{self.__title} by {self.__author}")
    
class Book(LibraryItem):
    def __init__(self, title, author, pages):
        super().__init__(title, author)
        self.__pages = pages

    def get_info(self):
        return (f"Book: {super().get_info()} pages: {self.__pages}")
    
class Magazine(LibraryItem):
    def __init__(self, title, author, releasedate):
        super().__init__(title, author)
        self.__releasedate = releasedate

    def get_info(self):
        return (f"Book: {super().get_info()} pages: {self.__releasedate}")
    
class DVD(LibraryItem):
    def __init__(self, title, author, duration):
        super().__init__(title, author)
        self.__duration = duration

    def get_info(self):
        return (f"Book: {super().get_info()} pages: {self.__duration}")
    

book = Book("The River and The Source", "Margaret Ogola", 200)
magazine = Magazine("The Forbes", "Michele Bailey", "08/08/2025")
dvd = DVD("Tha Daily Show", "Trevor Noah", 120)

# get info
print(book.get_info())
print(magazine.get_info())
print(dvd.get_info())

print(book.borrow_item())   # Borrow book
print(book.borrow_item())   # Try borrowing again
print(book.return_item())   # Return book
print(book.return_item())   # Try returning again

print(magazine.borrow_item())  # Borrow magazine
print(dvd.borrow_item())       # Borrow DVD