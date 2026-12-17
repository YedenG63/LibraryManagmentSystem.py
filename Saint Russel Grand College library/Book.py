import csv # to store books into csv file
# Define the class book
class Book:
    """Inside the class create the method that will determine the objects of class book""" 
    def __init__(self, book_Id:str, title:str, author:str):
        self.Book_Id = book_Id
        self.Title = title
        self.Author = author
        self.Is_Available = True
    """Introduce another method that will define how a instance of the book class will look like
    as a string"""
    def __str__(self):
        return(f"Book_Id: {self.Book_Id}, "
               f"Title: {self.Title}, "
               f"Author: {self.Author}, "
               f"Is_Availabe: {'Yes' if self.Is_Available else 'No'}")

    """Introduce another method that will track the book avilability and decide
      whether to borrow or not"""
    def book_borrow(self):
        if not self.Is_Available:
            return(f"Book: {self.Title}: {self.Book_Id} is currently not available")
        self.Is_Available = False
    """Introduce another method that will check the book if it was borrowed
      and return the book in the library"""
    def book_checkin(self):
        if self.Is_Available:
            return (f"The book:{self.Title}:{self.Book_Id} was not borrowed")
        self.Is_Available = True
        return (f"Thank you for returning the book:{self.Title}:{self.Book_Id}")

    """add another method that allows the librarian to check the books status"""
    def book_status(self):
        if self.Is_Available:
            status = 'Available'
        else:
            status = 'Unavailable'
        return( f"Book_Id: {self.Book_Id}, Title: {self.Title}, "
               f"Author: {self.Author}, Is_Availabe: {status}")  

    """Define a method that would convert a book into a string for storing it in a fille"""
    def to_CSV(self):
        return f"{self.Book_Id}, {self.Title}, {self.Author}, {self.Is_Available}"

# creating a csv file to store books
books = [
    ['B1010', 'Solo Leveling', 'Jack Sparow','False'],
    ['B1012', 'Of Mice And Men', 'John Steinbek','True'],
    ['B1011', 'Pride And Prejudice','Jane Austen','True'],
    ['B1013', 'Little Prince','Antoine de Saint-Exupery','True'],
    ['B1014', 'Half of a Yellow Sun','Chimamanda Ngozi','False'],
    ['B1015', 'Bigger than Africa','Wole Soyinka','False'],
    ['B1016', 'The pearl','John steinbek','True']
]

with open("Books.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    #define the colum headers
    writer.writerow(['Book_Id', 'Title', 'Author','Is_Available'])
    #insert all books into the file
    writer.writerows(books)
