from utils import database

USER_CHOICE = """Enter:
- 'a' to add new book
- 'l' to list all books
- 'r' to mark a book as read
- 'd' to delete a book
- 'q' to quit

Your choice: """


def menu():
    database.create_book_file()
    user_input = input(USER_CHOICE)
    if user_input == "q":
        print("YOU QUIT !!!")
    while user_input != "q":
        if user_input == "a":
            add_book()
        elif user_input == "l":
            list_book()
        elif user_input == "r":
            mark_as_read()
        elif user_input == "d":
            delete_book()
        else:
            print("Wrong input. Please Try Again")

        user_input = input(USER_CHOICE)


def add_book():
    name = input('Enter Book Name: ')
    author = input('Enter Author Name: ')

    database.add_book(name, author)


def list_book():
    try:
        books = database.list_book()
        for book in books:
            try:
                read = 'YES' if book.get('read') == '1' else 'NO'
                print(f"{book.get('name', 'Unknown')} by {book.get('author', 'Unknown')}, read: {read}")
            except Exception as e:
                print(f"Error processing book: {e}")
    except Exception as e:
        print(f"Error fetching books from database: {e}")
def mark_as_read():
    name = input("Enter the name of the book you just finished reading: ")
    author = input("Enter the name of the author: ")

    database.mark_book_as_read(name, author)


def delete_book():
    name = input("Enter the name of the book you want to delete: ")
    author = input("Enter the name of the author: ")
    database.del_book(name, author)


menu()
