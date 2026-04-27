import datetime


def return_issued_book(books, issued_records):
    if not issued_records:
        print("There are no issued books in the system.")
        return

    title = input("Enter the title of the book being returned: ").strip()
    student_name = input("Enter student name: ").strip()

    active_records = [
        record for record in issued_records
        if record["title"].lower() == title.lower()
        and record["student_name"].lower() == student_name.lower()
        and record["return_date"] is None
    ]

    if not active_records:
        print("No matching active issued record found for that student and book.")
        return

    if len(active_records) > 1:
        print(f"Found {len(active_records)} active records for '{title}' by {student_name}. Returning the first one.")

    record = active_records[0]
    return_date = _read_date("Enter return date (YYYY-MM-DD): ")
    if return_date is None:
        return

    record["return_date"] = return_date
    overdue_days = (return_date - record["due_date"]).days
    overdue_days = max(0, overdue_days)
    fine = _calculate_fine(overdue_days)
    record["fine"] = fine

    books[record["title"]]["available"] += 1

    print("Return Summary")
    print("-" * 30)
    print(f"Book title  : {record['title']}")
    print(f"Student     : {record['student_name']}")
    print(f"Issued on   : {record['issue_date']:%Y-%m-%d}")
    print(f"Due date    : {record['due_date']:%Y-%m-%d}")
    print(f"Returned on : {return_date:%Y-%m-%d}")
    if overdue_days > 0:
        print(f"Overdue days: {overdue_days}")
        print(f"Fine amount : Rs {fine}")
        print("Please collect the fine at the library counter.")
    else:
        print("Returned on time. No fine is due.")


def _calculate_fine(overdue_days):
    if overdue_days <= 0:
        return 0

    fine = 0
    remaining = overdue_days
    weekly_multiplier = 1
    week_number = 1

    while remaining > 0:
        weekly_multiplier *= week_number
        daily_rate = 10 * weekly_multiplier
        days_this_week = min(remaining, 7)
        fine += daily_rate * days_this_week
        remaining -= days_this_week
        week_number += 1

    return fine


def _read_date(prompt):
    raw = input(prompt).strip()
    try:
        return datetime.datetime.strptime(raw, "%Y-%m-%d").date()
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return None
