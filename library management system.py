from display import print_book_list, print_menu
from add_book import add_book_record
from issue import issue_book_to_student
from return_book import return_issued_book
from issued_records import print_issued_records


class Library:
    def __init__(self):
        self.books = {}
        self.issued_records = []
        self._load_sample_books()

    def _load_sample_books(self):
        self.books = {
            "The Alchemist": {"author": "Paulo Coelho", "copies": 3, "available": 3},
            "1984": {"author": "George Orwell", "copies": 2, "available": 2},
            "To Kill a Mockingbird": {"author": "Harper Lee", "copies": 2, "available": 2},
        }

    def run(self):
        while True:
            print_menu()
            choice = input("Enter your choice: ").strip()
            print()

            if choice == "1":
                print_book_list(self.books)
            elif choice == "2":
                add_book_record(self.books)
            elif choice == "3":
                issue_book_to_student(self.books, self.issued_records)
            elif choice == "4":
                return_issued_book(self.books, self.issued_records)
            elif choice == "5":
                print_issued_records(self.issued_records)
            elif choice == "6":
                print("Thank you for using the library system. Goodbye!")
                break
            else:
                print("Invalid choice. Please select a valid option from the menu.")

            print("\n" + "=" * 60 + "\n")


if __name__ == "__main__":
    library = Library()
    library.run()
