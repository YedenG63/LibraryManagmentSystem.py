from Book import Book
from LoanRecords import LoanRecords
from Member import Member
from datetime import date, timedelta
import csv # to read and write library data into csv file
import os # to check file existence and manage file paths

#define class library
class Library:
    def __init__(self, library_name:str):
        self.Library_Name = library_name
        self.books: dict = {}
        self.members:dict = {}
        self.loan_records: dict = {}
    #define all the file used to store the librar's data
        self.books_file = 'Books.csv'
        self.members_file = 'Member.csv'
        self.loan_records_file = 'Loans.csv'

    """Define a method that can retieve all the members from the members fille"""
    def load_members(self):
        #check if the fille exists
        if not os.path.exists(self.members_file):
            return
        #read the members file
        with open(self.members_file, "r", newline="") as file:
            reader = csv.DictReader(file)
        # convert each row into a member ogject
            for row in reader:
                member = Member(
                row['First_Name'],
                row['Last_Name'],
                row['Member_Id'],
                row['Email'])
                borrowed_books = row.get("borrowed_books", "")
                member.borrowed_books = borrowed_books.split("|") if borrowed_books else []
                # register member
                self.members[row['Member_Id']] = member

    """A function that would add a new book"""
    def add_book(self,book:Book)->tuple[bool,str]:
        #check if the book already exists.
       if book.Book_Id in self.books:
           return False, "The book already exists!"
       #if the book does not exist reister it
       self.books[book.Book_Id] = book
       #save the books
       self.save_books()
       return True, "book successfully registered"


    """A method that will delete a book """
    def book_remove(self,Book_Id:str)->tuple[bool,str]:
        #check if the book already extists
        if Book_Id not in self.books:
            return False, "The book does not exists!"
        #check if the book is in the library not on loan 
        if not self.books[Book_Id].Is_Available:
            return False, "book is currently borrowed"
        #other than the following condition delete the book 
        del self.books[Book_Id]
        #save the books
        self.save_books()
        return True, "Book deleted"

    """a method that lists the available books """
    def available_books(self)->list:
        available_books = []
        for book in self.books.values():
            #check available books.
            if book.Is_Available:
                available_books.append(book)
        return available_books



    """Method to register a member"""
    def register_member(self,member:Member)->tuple[bool, str]:
        #check if the member already exists
        if member.Member_Id in self.members:
            return False, "The member already registered!"
        # if the member not registered register them
        self.members[member.Member_Id] = member
        #save the members
        self.save_members()
        return True, "Member succesfully registered"
    

    """method that allows to remove a member"""
    def remove_member(self,member_id:str)->tuple[bool,str]:
        #check if the member is registered
        if member_id not in self.members:
            return False, "member is not registered"
        del self.members[member_id]
        #save the members
        self.save_members()
        return True, "member removed!"


    """load books"""
    def load_books(self):
            #check if the fille exists
            if not os.path.exists(self.books_file):
                return
            #read the books file
            with open(self.books_file, "r", newline="") as file:
                reader = csv.DictReader(file)
            # convert each row into a book ogject
                for row in reader:
                    book = Book(
                    row['Book_Id'],
                    row['Title'],
                    row['Author'])
                    # get the book's availability status
                    book.Is_Available = row.get("Is_Available","True") == "True"
                    # register the book
                    self.books[row['Book_Id']] = book


    """load loan records"""
    def load_loan_records(self):
        #check if the fille exists
        if not os.path.exists(self.loan_records_file):
            return
        #read the loanrecords file
        with open(self.loan_records_file, "r", newline="") as file:
            reader = csv.DictReader(file)
            # convert each row into a book ogject
            for row in reader:
                loan_record = LoanRecords(
                    row['Loan_Record_Id'],
                    row['Member_Id'],
                    row['Book_Id'])
                    # get the loan record dates
                loan_record.Loan_Date = row['Loan_Date'] 
                loan_record.Due_Date = row['Due_Date']
                loan_record.Return_Date = row.get('return_date') or None 
                # register the loan
                self.loan_records[row['Loan_Record_Id']] = loan_record
                #synchronize active loans
                if loan_record.Return_Date is None:
                    member = self.members.get(loan_record.Member_Id)
                    book = self.books.get(loan_record.Book_Id)
                    if member and book:
                        if book.Book_Id not in member.borrowed_books:
                            member.borrowed_books.append(book.Book_Id)
                        #update the book status
                        book.Is_Available = False
                


    """find a book"""
    def search_book(self,book_id:str)-> tuple[str,bool]:
        #check if the book esist
        if book_id not in self.books:
            return False, "The book does not exists!"
        # check if the book is in the libary
        if book_id in self.books:
            book = self.books[book_id]
            return True, str(book)



    """find member"""
    def search_member(self,member_id:str)->tuple[bool,str]:
        #check if member is registered
        if member_id not in self.members:
            return False, "member is not registered"
        # check form the member and return him
        if member_id in self.members:
            member = self.members[member_id]
        return True, str(member)


    """Define a function that will allow a member to borrow a book"""
    def borrow_book(self,Book_Id:str, Memeber_Id:str)->tuple[bool,str]:
        #check if member exist
        if Memeber_Id not in self.members:
            return False, "member not registered"
        #check if the book exists
        if Book_Id not in self.books:
            return False, "book does not exist"
        #retreive the member and the book
        member = self.members[Memeber_Id]
        book = self.books[Book_Id]
        # check if the book has been borrowed
        if not book.Is_Available:
            return False, " book currently unavailable"
        #check the member borrowing limit
        if len(member.borrowed_books) >= member.borrow_limit:
            return False, "Member has reached borrow limit" 
        #add the book into the member borowed books
        member.borrowed_books.append(Book_Id)
        #update the book status
        book.Is_Available = False
        #save all
        self.save_books()
        self.save_members()
        self.save_loan_record()
        return True,"book borrowed"


    """Define method that returns a book"""
    def return_book(self,Book_Id:str, Member_Id:str)-> tuple[bool,str]:
        #check if the member exist
        if Member_Id not in self.members:
            return False, "Member not registered"
        #check if the book exists
        if Book_Id not in self.books:
            return False, " book does not exists"
        #retreive the meber and the book
        member = self.members[Member_Id]
        book = self.books[Book_Id]
        #check if the memeber borrowed the book
        if Book_Id not in member.borrowed_books: 
            return False, "Member did not borrow this book"
        # find the loan record
        for loan_record in self.loan_records.values():
            if(loan_record.Book_Id == Book_Id
            and loan_record.Member_Id == Member_Id
            and loan_record.Return_Date is None):
                # remove the book from the members borrowed books
                member.borrowed_books.remove(Book_Id)
                #update the book status
                book.Is_Available = True
                #update the return date
                loan_record.Return_Date = str(date.today())
                #save all
                self.save_members()
                self.save_books()
                self.save_loan_record()
                return True, "Thank you for returning the book!"
        return False,"loan record not found"



    """save loan method"""
    def save_loan_record(self):
         #open the loan records file
        with open(self.loan_records_file, "w", newline="") as file:
            writer = csv.writer(file)

            #define the column names
            writer.writerow(["Loan_Record_Id", "Member_Id",
                         "Book_Id", "Loan_Date",
                         "Due_Date", "Return_Date"])
            #save the records
            #save all loan records
            for loan_record in self.loan_records.values():
                writer.writerow([
                    loan_record.Loan_Record_Id,
                    loan_record.Member_Id,
                    loan_record.Book_Id,
                    loan_record.Loan_Date,
                    loan_record.Due_Date,
                    loan_record.Return_Date
                ])
    """save new members"""
    def save_members(self):
        #open the members file
        with open(self.members_file, "w", newline="") as file:
            writer = csv.writer(file)

            #define the column headers
            writer.writerow(["First_Name", "Last_Name",
                         "Member_Id", "Email", "borrowed_books"])

            #save all registered members
            for member in self.members.values():
                writer.writerow([
                    member.First_Name,
                    member.Last_Name,
                    member.Member_Id,
                    member.Email,
                    "|".join(member.borrowed_books)
                ])

    """save new books"""
    def save_books(self):
        #open the books file
        with open(self.books_file, "w", newline="") as file:
            writer = csv.writer(file)

            #define the column headers
            writer.writerow(["Book_Id", "Title",
                         "Author", "Is_Available"])

            #save all registered books
            for book in self.books.values():
                writer.writerow([
                    book.Book_Id,
                    book.Title,
                    book.Author,
                    book.Is_Available
                ])