def add_book_record(books):
    title = input("Enter the book title: ").strip()
    if not title:
        print("Book title cannot be empty.")
        return

    author = input("Enter the book author: ").strip()
    copies = _read_integer("How many copies are you adding? ")
    if copies is None or copies <= 0:
        print("Please enter a valid positive number for copies.")
        return

    record = books.get(title)
    if record:
        record["copies"] += copies
        record["available"] += copies
        print(f"Updated '{title}' with {copies} additional copies.")
    else:
        books[title] = {"author": author or "Unknown", "copies": copies, "available": copies}
        print(f"Added '{title}' by {author or 'Unknown'} with {copies} copies.")


def _read_integer(prompt):
    raw = input(prompt).strip()
    if not raw:
        return None
    if not raw.isdigit():
        print("Please enter a numeric value.")
        return None
    return int(raw)
