import datetime


def issue_book_to_student(books, issued_records):
    if not books:
        print("No books are available to issue.")
        return

    from display import print_book_list
    print_book_list(books)

    title = input("Enter the exact title of the book to issue: ").strip()
    book = books.get(title)
    if not book:
        print(f"No book found with title '{title}'.")
        return
    if book["available"] <= 0:
        print(f"Sorry, '{title}' is currently not available.")
        return

    student_name = input("Enter student name: ").strip()
    if not student_name:
        print("Student name is required.")
        return

    issue_date = _read_date("Enter issue date (YYYY-MM-DD): ")
    if issue_date is None:
        return

    days = _read_integer("Enter number of days for issue: ")
    if days is None or days <= 0:
        print("Please issue for at least one day.")
        return

    due_date = issue_date + datetime.timedelta(days=days)
    issued_records.append({
        "title": title,
        "student_name": student_name,
        "issue_date": issue_date,
        "days_issued": days,
        "due_date": due_date,
        "return_date": None,
        "fine": 0,
    })
    book["available"] -= 1

    print("Book issued successfully!")
    print("Issue Summary")
    print("-" * 30)
    print(f"Book title  : {title}")
    print(f"Student     : {student_name}")
    print(f"Issue date  : {issue_date:%Y-%m-%d}")
    print(f"Due date    : {due_date:%Y-%m-%d}")
    print(f"Days issued : {days}")
    print("Fine policy : After due date, a daily fine is applied as follows:")
    print("  1st week -> 10 Rs/day")
    print("  2nd week -> 20 Rs/day")
    print("  3rd week -> 60 Rs/day")
    print("  4th week -> 240 Rs/day, then multiply by week number as the cycle continues.")


def _read_date(prompt):
    raw = input(prompt).strip()
    try:
        return datetime.datetime.strptime(raw, "%Y-%m-%d").date()
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return None


def _read_integer(prompt):
    raw = input(prompt).strip()
    if not raw:
        return None
    if not raw.isdigit():
        print("Please enter a numeric value.")
        return None
    return int(raw)
