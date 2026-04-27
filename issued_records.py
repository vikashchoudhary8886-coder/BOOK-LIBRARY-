def print_issued_records(issued_records):
    if not issued_records:
        print("No issued book records exist.")
        return

    print("Current Issued Book Records")
    print("-" * 35)
    for index, record in enumerate(issued_records, start=1):
        print(f"Record {index}")
        print(f"Book title  : {record['title']}")
        print(f"Student     : {record['student_name']}")
        print(f"Issue date  : {record['issue_date']:%Y-%m-%d}")
        print(f"Due date    : {record['due_date']:%Y-%m-%d}")
        status = "Returned" if record["return_date"] else "Issued"
        print(f"Status      : {status}")
        if record["return_date"]:
            print(f"Return date : {record['return_date']:%Y-%m-%d}")
            print(f"Fine paid   : Rs {record['fine']}")
        print("-" * 35)
