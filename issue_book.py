# issue_book.py
from utils import available_books, issued_books

def issue_book(book_id):
    if book_id in available_books:
        issued_books[book_id] = available_books.pop(book_id)
        print(f"Book '{issued_books[book_id]}' issued successfully!")
    else:
        print("Wrong book ID!")