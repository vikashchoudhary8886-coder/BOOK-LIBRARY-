def print_menu():
    print("Library Management System")
    print("=" * 25)
    print("1. Show available books")
    print("2. Add a new book")
    print("3. Issue a book")
    print("4. Return a book")
    print("5. Show issued book records")
    print("6. Exit")


def print_book_list(books):
    if not books:
        print("No books are currently registered in the library.")
        return

    print("Available Library Books")
    print("-" * 30)
    for title, data in books.items():
        print(f"Title : {title}")
        print(f"Author: {data['author']}")
        print(f"Total copies: {data['copies']}")
        print(f"Available   : {data['available']}")
        print("-" * 30)