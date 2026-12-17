from Book import Book
from Member import Member
from datetime import date, timedelta 
import csv # to store loan records into cav file

#define LoanRecords class
class LoanRecords:
    loan_period = 30 
    def __init__(self, loan_record_id:str, member_id:str, book_id:str):
        self.Loan_Record_Id = loan_record_id
        self.Member_Id = member_id
        self.Book_Id = book_id
        self. Loan_Date: str = str(date.today())
        self.Due_Date: str = str(
            (date.today()) + timedelta(days=self.loan_period)
            )
        self.Return_Date = None
    
    """Define a method that will return the loan record as a string"""
    def __str__(self):
        return_date = self.Return_Date_Date if self.Return_Date else 'Book not returned!'
        return(
            f" Loan record: {self.Loan_Record_Id}, " 
            f"member id: {self.Member_Id}, "
            f"book id: {self.Book_Id}, "
            f"loan date: {self. Loan_Date}, "
            f"due date: {self.Due_Date}, "
            f"return date: {return_date}"
        )

    """Create a method that allows the librarian to check the days until due date"""
    def days_until_due(self) -> int|None:
        if self.Return_Date is not None:
            return None
        return_date = date.fromisoformat(self.Due_Date)
        days_until_due = (return_date - date.today()).days
        return days_until_due

    """Define a method that allows the librariean to check if the book is over due date"""
    def is_over_due_date(self) -> tuple [bool,str]:
        """check if the book has already been returned"""
        if self.Return_Date is not None:
            return False, "The book has already been returned!"
        """check if it is not over due date"""
        due_date = date.fromisoformat(self.Due_Date)
        if due_date < date.today():
            return True, "Book is overdue"
        else:
            return False, "the book is not yet overdue"


    """Define a method that returns the summary of a loan"""
    def loan_summary(self)->str:
        """check the loan status"""
        if self.Return_Date is not None:
            status = 'Returned'
        elif date.fromisoformat(self.Due_Date) < date.today():
            status = 'Overdue'
        else:
            status = 'Active loan'
        """loan sumary"""
        return(
            f" loan record id: {self.Loan_Record_Id}\n "
            f" member id: {self.Member_Id}\n "
            f" book id: {self.Book_Id}\n "
            f" date: {self.Loan_Date}\n "
            f" due: {self.Due_Date}"
        )


    """implement a method that would convert a loan's datails
      into a string for storing it in a fille"""
    def to_CSV(self)->str:
        return f"{self.Loan_Record_Id}, {self.Member_Id}, {self.Book_Id}, {self.Loan_Date},{self.Due_Date}"
    

loans = [
    ['L1010','SRGC-1010','B1010', '2026-12-16', '2027-01-15', ''],
    ['L1011','SGRC-101','B1014', '2026-12-10', '2027-01-09', ''],
    ['L1012','SGRC-1063','B1015', '2026-12-31', '2026-12-15']
]

with open("Loans.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    #define the colum headers
    writer.writerow(['Loan_Record_Id', 'Member_Id', 'Book_Id','Loan_Date','Due_Date','Return_Date'])
    #insert all members into the file
    writer.writerows(loans)

    