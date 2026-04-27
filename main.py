# main.py
from add_book import add_book
from issue_book import issue_book
from return_book import return_book
from show_books import show_available_books, show_issued_books

def library_system():
    while True:
        print("\n--- Library Management System ---")
        print("1. Add Book")
        print("2. Issue Book")
        print("3. Return Book")
        print("4. Show Available Books")
        print("5. Show Issued Books")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            book_id = input("Enter Book ID: ")
            book_name = input("Enter Book Name: ").upper()
            add_book(book_id, book_name)

        elif choice == "2":
            book_id = input("Enter Book ID to issue: ")
            issue_book(book_id)

        elif choice == "3":
            book_id = input("Enter Book ID to return: ")
            return_book(book_id)

        elif choice == "4":
            show_available_books()

        elif choice == "5":
            show_issued_books()

        elif choice == "6":
            print("Exiting Library Management System. Goodbye!")
            break

        else:
            print("Invalid choice! Please try again.")


library_system()