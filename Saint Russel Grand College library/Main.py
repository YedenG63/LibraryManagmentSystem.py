from Book import Book
from LoanRecords import LoanRecords
from Member import Member
from Library import Library


#crate the user interferance menue
def menue():
    print("\nSAINT RUSSEL GRAND COLLEGE LIBRARY")
    print("1. Register a book")
    print("2. Delete a book")
    print("3. Find a book")
    print("4. Display books")
    print("5. Register a member")
    print("6. Delete a member")
    print("7. Find a member")
    print("8. Borrow a book")
    print("9. Return a book")
    print("10. View loan records")
    print("11. exit")
def main():
    #create the library
    Srgc_libray = Library('Saint Russel Grand College Library')
    # load all the library's data
    try:
        Srgc_libray.load_members()
        Srgc_libray.load_books()
        Srgc_libray.load_loan_records()
    except OSError as error:
        print(f"Error loading library files: {error}")
        return
    except KeyError as error:
        print(f"Missing CSV column: {error}")
        return

    while True:
        menue()
        #get the user's choice
        choice = input("Enter command: ")
        if choice == "1":
            book_id = input("Book_Id: ")
            title = input("Title: ")
            author = input("Author: ")
            book = (book_id,title,author)
            Srgc_libray.add_book(book)
            print(f"{book_id}, {title} added succesfully ")
        elif choice == "2":
            book_id = input("Book_Id: ")
            Srgc_libray.book_remove(book_id)
            print (f"{book_id}, {title} deleted succesfully")
        elif choice == "3":
            book_id = input("Book_Id: ")
            Srgc_libray.search_book(book_id)
        elif choice == "4":
             Srgc_libray.load_books
             for book in Srgc_libray.books.values():
                 print (book)
        elif choice == "5":
            member_id = input("member_Id: ")
            first_name = input("First_Name: ")
            last_name = input("Last_Name: ")
            email = input("Email: ")
            member = (member_id, first_name, last_name, email)
            Srgc_libray.register_member(member)
            print(f"{first_name}+ ' ' {last_name} regestered succesfully")
        elif choice == "6":
            member_id = input("member_Id: ")
            Srgc_libray.remove_member(member_id)
            print("member id: {member_id} removed succesfully")
        elif choice == "7":
            member_id = input("member_Id: ")
            Srgc_libray.search_member(member_id)
        elif choice == "8":
            member_id = input("Member_Id: ")
            book_id = input("Book_Id: ")
            Srgc_libray.borrow_book(book_id, member_id)
            print(f"{book_id} succesfully borrowed by {member_id}")
        elif choice == "9":
            member_id = input("Member_Id: ")
            book_id = input("Book_Id: ")
            Srgc_libray.return_book(book_id, member_id)
            print(f"{book_id} succesfully returned by {member_id}")
        elif choice == "10":
            for loan_record in Srgc_libray.loan_records.values():
                print(loan_record)
        elif choice == "11":
            break
        else:
            print("incalid command!!!")

if __name__ =="__main__":
    main()
