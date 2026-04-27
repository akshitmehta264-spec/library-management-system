# add_book.py
from utils import available_books

def add_book(book_id, book_name):
    available_books[book_id] = book_name

    print(f"Book '{book_name}' added successfully!")