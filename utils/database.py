"""
Concerned with storing and retrieving books from a csv file.
format of the csv file:

name,author,read\n
"""

books_file = 'books.txt'


def create_book_file():
    with open(books_file, 'w'):
        pass        #just to make sure file is there when you list books without adding anything.


def add_book(name, author):
    with open('books_file', 'a') as file:
        file.write(f'{name},{author},0\n')


def list_book():
    with open('books_file', 'r') as file:
        lines = [line.strip().split(',') for line in file.readlines()]

    return [
        {'name': line[0], 'author': line[1], 'read': line[2]}
        for line in lines
    ]


def mark_book_as_read(name, author):
    books = list_book()
    for book in books:
        if book['name'] == name and book['author'] == author:
            book['read'] = '1'
    _save_all_books(books)


def _save_all_books(books):
    with open('books_file', 'w') as file:
        for book in books:
            file.write(f"{book['name']},{book['author']},{book['read']}\n")


def del_book(name, author):
    books = list_book()
    books = [book for book in books if book['name'] != name and book['author'] != author]
    _save_all_books(books)
