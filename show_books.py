# show_books.py
from utils import available_books, issued_books

def show_available_books():
    if available_books:
        print("\nAvailable Books:")
        for book_id, book_name in available_books.items():
            print(f"{book_id}: {book_name}")
    else:
        print("No books available!")

def show_issued_books():
    if issued_books:
        print("\nIssued Books:")
        for book_id, book_name in issued_books.items():
            print(f"{book_id}: {book_name}")
    else:
        print("No books have been issued!")
