from Book import Book
from LoanRecords import LoanRecords
from Member import Member
from datetime import date, timedelta
import csv # to read and write library data into csv file
import os # to check file existence and manage file paths

#test of book class
# Book1 = Book('B1010','Solo Leveling','Jack Sparow')
# print(Book1)

#test the methods
# Book1 = Book('B1010','Solo Leveling','Jack Sparow')
# print(Book1.book_borrow())
# print(Book1.book_checkin())

#test the book status method
# Book1 = Book('B1010','Solo Leveling','Jack Sparow')
# print(Book1.book_status())

#test member class 
# member1 = Member('Ada', 'Lovelace', 'SRGC-01A', 'ada@example.com')

# print(member1)
# print(member1.can_borrow())

#test can borrow book and borrow book methods
# member1 = Member('Ada', 'Lovelace', 'SRGC-01A', 'ada@example.com')
# Book1 = Book('B1010','Solo Leveling','Jack Sparow')
# print(member1)
# print(member1.can_borrow())
# print(member1.borrow_book('B1010')) 

#test return book and borrow book methods
# member1 = Member('Ada', 'Lovelace', 'SRGC-01A', 'ada@example.com')
# Book1 = Book('B1010','Solo Leveling','Jack Sparow')
# print(member1)
# print(member1.can_borrow())
# print(member1.borrow_book('B1010'))   
# print(member1.return_book('B1010'))
            
#test to csv method
# member1 = Member('Ada', 'Lovelace', 'SRGC-01A', 'ada@example.com')
# Book1 = Book('B1010','Solo Leveling','Jack Sparow')
# print(member1.borrow_book('B1010')) 
# print(member1.to_CSV())

#test borrowing status method
# member1 = Member('Ada', 'Lovelace', 'SRGC-01A', 'ada@example.com')
# Book1 = Book('B1010','Solo Leveling','Jack Sparow')
# print(member1.borrow_book('B1010')) 
# print(member1.borrow_status())

#test loan record class

#test loanrecord str method
# loan1 = LoanRecords('L1010','SRGC-01A','B1010')
# print(loan1)

#test days until due method
# loan1 = LoanRecords('L1010','SRGC-01A','B1010')
# print(loan1.days_until_due())

#test is over due method       
# loan1 = LoanRecords('L1010','SRGC-01A','B1010')
# print(loan1.is_over_due_date())

#test loan summary method       
# loan1 = LoanRecords('L1010','SRGC-01A','B1010')  
# print(loan1.loan_summary())  

#test libray class

# library = Library('Saint Russel Grand College library')
# print(library.Library_Name)

#test add book method
# library1 = Library ('Saint Russel Grand College library')
# Book1 = Book('B1010','Solo Leveling','Jack Sparow')
# print(library1.add_book(Book1))

#test book remove
# library1 = Library ('Saint Russel Grand College library')
# Book1 = Book('B1010','Solo Leveling','Jack Sparow') 
# print(library1.add_book(Book1))  
# print(library1.book_remove('B1010'))

#test available book method
# library1 = Library ('Saint Russel Grand College library')
# for book in library1.available_books():
#     print(book)
#test register member method
# library1 = Library ('Saint Russel Grand College library')
# member1 = Member('Ada', 'Lovelace', 'SRGC-01A', 'ada@example.com')
# print(library1.register_member(member1))

#test remove member method
# library1 = Library ('Saint Russel Grand College library')
# member1 = Member('Ada', 'Lovelace', 'SRGC-01A', 'ada@example.com')
# print(library1.register_member(member1))
# print(library1.remove_member('SRGC-01A'))

# Test load_members method
# library1 = Library("Saint Russel Grand College library")

# library1.load_members()

# # Check how many members were loaded
# print("Total members:", len(library1.members))

# # Display all registered members
# for member in library1.members.values():
#     print(member)

# # Retrieve George Russel
# print(library1.members.get("SRGC-1063", "Member not found!")

#Test load_books method
# library1 = Library("Saint Russel Grand College library")

# library1.load_books()

# print("Total books:", len(library1.books))

# # Display all registered books
# for book in library1.books.values():
#     print(book)

# Test loan records
# library1 = Library("Saint Russel Grand College library")

# library1.load_loan_records()

# print("Total loan records:", len(library1.loan_records))

# for loan_record in library1.loan_records.values():
#     print(loan_record)

#test search book method
# library1 = Library("Saint Russel Grand College library")

# library1.load_books()

# print(library1.search_book("B1010"))

#test search member
# library1 = Library("Saint Russel Grand College library")
# library1.load_members()
# member1 = Member('Ada', 'Lovelace', 'SRGC-01A', 'ada@example.com')
# print(library1.search_member('SRGC-101'))

# test borrow book method
# library1 = Library("Saint Russel Grand College library")

# library1.load_members()
# library1.load_books()

# # check book availability
# print("Book available:", library1.books["B1010"].Is_Available)

# # borrow book
# print(library1.borrow_book("B1010", "SRGC-1063"))


#test return book method
# library1 = Library("Saint Russel Grand College library")

# #load library data
# library1.load_members()
# library1.load_books()
# library1.load_loan_records()

# #check before returning
# print("Before returning:")
# print(library1.books["B1010"].Is_Available)
# print(library1.members["SRGC-1010"].borrowed_books)
# print(library1.loan_records["L1010"].Return_Date)

# #return the book
# print(library1.return_book("B1010", "SRGC-1010"))

# #check after returning
# print("After returning:")
# print(library1.books["B1010"].Is_Available)
# print(library1.members["SRGC-1010"].borrowed_books)
# print(library1.loan_records["L1010"].Return_Date)

# #attempt to return the same book again
# print(library1.return_book("B1010", "SRGC-1010"))    

# print(library1.members["SRGC-1010"].borrowed_books)
# print(library1.loan_records["L1010"])


