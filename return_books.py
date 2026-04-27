# return_book.py
from utils import available_books, issued_books

def return_book(book_id):
    if book_id in issued_books:
        available_books[book_id] = issued_books.pop(book_id)
        print(f"Book '{available_books[book_id]}' returned successfully!")
    else:
        print("Wrong book ID!")