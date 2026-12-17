import csv # to read and write book data into csv files

# Initialise class 
from Book import Book 
class Member:
    #define the borrow limit
    borrow_limit = 5 
    def __init__(self, first_name:str, last_name:str, member_id:str, email: str):
        self.First_Name = first_name
        self.Last_Name = last_name
        self.Member_Id = member_id
        self.Email = email
        self.borrowed_books: list = []
    """Define a method that will display the member's detail as a string""" 
    def __str__(self):
        return (
            f"Member_Id: {self.Member_Id}, "
            f"First_Name: {self.First_Name}, "
            f"Last_Name: {self.Last_Name}, "
            f"Email: {self.Email}"
        )   
    """Define a method that check if the meber can borrow a book(within the borrow limit)"""
    def can_borrow(self) -> tuple [bool,str]:
        if len(self.borrowed_books) >= self.borrow_limit:
            return False, "Member has exided borrow limit they must return atleast one book to borrow again."
        else:
            return True, "Member can borrow a book."


    """Define a method that add to the list of the members borowed books when they borrow"""
    def borrow_book (self,book_Id:str) -> tuple[bool,str,list]:
        """check that the memebr can borrow a book"""
        can_borrow_message = self.can_borrow
        if not self.can_borrow:
            return False,"Member has exided borrow limit they must return atleast one book to borrow again."
        if book_Id in self.borrowed_books:
            return False, "book already borrowed by the member "
        self.borrowed_books.append(book_Id)
        return self.borrowed_books
   
    """Define a method that removes a book from a members  borwed books list when thay return it"""
    def return_book(self, book_Id:str,)-> tuple[bool,str]:
        """check that the book returned was borrowed"""
        if book_Id in self.borrowed_books:
            self.borrowed_books.remove(book_Id)
            return True, "Thank you for returning the book!"
        return False, "The book was not borrowed!"

    """Define a method that would convert a member's info into a string for storing it in a fille"""
    def to_CSV(self):
        """convert the borrowed list into a string """
        borrowed = '|'.join(self.borrowed_books)
        return f"{self.Member_Id}, {self.First_Name}, {self.Last_Name}, {self.Email}, {borrowed}."
    

    """Implement a method that show the member borrow status"""
    def borrow_status(self)->str:
        """gets the length of the borrowed books list over the borrow limit"""
        return(
            f"{self.Member_Id}, {self.First_Name}, {self.Last_Name}, "
            f"borrow_status: {len(self.borrowed_books)}/{self.borrow_limit}"
        )


# creating a csv file to store members
members = [
    ['Yedidya','Irishura','SRGC-101','yedidya@college.com'],
    ['Ishime','Mirielle','SRGC-102','mirielle@college.com'],
    ['Nathan','Smith','SRGC-1020','smith@college.com'],
    ['lamelo','Ball','SRGC-1010','laone@college.com'],
    ['Anthony','Edwards','SRGC-105','edwards5@college.com'],
    ['George','Russel','SRGC-1063','russel@college.com']
]

with open("Member.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    #define the colum headers
    writer.writerow(['First_Name', 'Last_Name', 'Member_Id', 'Email'])
    #insert all members into the file
    writer.writerows(members)
    
