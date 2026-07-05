import json
from book import Book
from datetime import datetime


class LibraryManager:
    def __init__(self):
        self.books = []

    def load_books(self) -> None:
        try:
            with open(
                "books.json",
                "r",
                encoding="utf-8"
                    ) as file:
                data = json.load(file)
                self.books = [
                    Book.from_dict(book) for book in data
                ]
        except (FileNotFoundError, json.JSONDecodeError):
            self.books = []

    def save_books(self) -> None:
        with open(
            "books.json",
            "w",
            encoding="utf-8"
                ) as file:
            json.dump(
                [book.to_dict() for book in self.books],
                file,
                indent=4,
                ensure_ascii=False
            )

    def add_book(self, book: Book) -> None:
        self.books.append(book)
        self.save_books()

    def get_book_parameters(self) -> None:
        title = input("What's the book title: ").strip().title()
        author = input("Who is the book author: ").strip().title()
        isbn = input("What is the book ISBN: ")
        isbn = self.get_valid_isbn(isbn)
        publish_year = input("What is the book publish year: ")
        publish_year = self.get_valid_year(publish_year)
        available = input("Is the book available: Yes / No ")
        available = self.get_valid_availability(available)
        book = Book(
                    title,
                    author,
                    isbn,
                    publish_year,
                    available
                    )
        self.add_book(book)

    def is_int(self, test_int: str) -> bool:
        try:
            int(test_int)
            return True
        except ValueError:
            return False

    def get_valid_int(self, input_data: str) -> int:
        while True:
            try:
                output = int(input_data)
                return output
            except ValueError:
                print("That wasn't a number.")
                input_data = input("please enter a valid number: ")

    def is_valid_isbn(
        self,
        test_isbn: str,
        ignore_book: Book | None = None
            ) -> bool:
        if not self.is_int(test_isbn):
            return False
        if len(test_isbn) != 13:
            return False
        test_isbn = int(test_isbn)
        for book in self.books:
            if book == ignore_book:
                continue
            if book.isbn == test_isbn:
                return False
        return True

    def get_valid_isbn(self, input_data: str) -> int:
        while True:
            input_data = self.get_valid_int(input_data)
            if len(str(input_data)) == 13:
                for book in self.books:
                    if input_data == book.isbn:
                        print("ISBN is already on another book.")
                        input_data = input("What is the book ISBN: ")
                        break
                else:
                    return input_data
            else:
                print("ISBN must contain exactly 13 digits.")
                input_data = input("What is the book ISBN: ")

    def is_valid_year(self, test_year: str) -> bool:
        if self.is_int(test_year):
            test_year = int(test_year)
            if 100 < test_year <= datetime.now().year:
                return True
            return False
        return False

    def get_valid_year(self, input_data: str) -> int:
        while True:
            input_data = self.get_valid_int(input_data)
            if 100 < input_data <= datetime.now().year:
                return input_data
            else:
                print("That wasn't a year.")
                input_data = input("please enter a valid year: ")

    def get_valid_availability(self, input_data: str) -> bool:
        while True:
            input_data = input_data.upper().strip()
            if input_data == "YES":
                return True
            if input_data == "NO":
                return False
            print("Please only input Yes / No depending on availability")
            input_data = input("Is the book available: Yes / No ")

    def remove_book(self, book: Book) -> None:
        self.books.remove(book)
        self.save_books()

    def search_by_title(self, title: str) -> list[Book]:
        title = title.strip().lower()
        found = []
        for book in self.books:
            if title in book.title.lower():
                found.append(book)
        return found

    def search_by_isbn(self, isbn: int) -> Book | None:
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None

    def search_by_author(self, author: str) -> list[Book]:
        author = author.strip().lower()
        found = []
        for book in self.books:
            if book.author.lower() == author:
                found.append(book)
        return found

    def search_by_publish_year(self, publish_year: int) -> list[Book]:
        found = []
        for book in self.books:
            if book.publish_year == publish_year:
                found.append(book)
        return found

    def update_title(self, book: Book, title: str) -> None:
        book.title = title.strip().title()

    def update_author(self, book: Book, author: str) -> None:
        book.author = author.strip().title()

    def update_isbn(self, book: Book, isbn: str) -> bool:
        if not self.is_valid_isbn(isbn, ignore_book=book):
            return False
        book.isbn = int(isbn)
        return True

    def update_publish_year(self, book: Book, publish_year: str) -> bool:
        if not self.is_valid_year(publish_year):
            return False
        book.publish_year = int(publish_year)
        return True

    def update_availability(self, book: Book) -> None:
        book.available = not book.available

    def update_book(
        self,
        book: Book,
        *,
        title: str | None = None,
        author: str | None = None,
        isbn: str | None = None,
        publish_year: str | None = None,
        availability: bool | None = None,
    ) -> bool:
        if title is not None:
            self.update_title(book, title)
        if author is not None:
            self.update_author(book, author)
        if isbn is not None:
            if not self.update_isbn(book, isbn):
                return False
        if publish_year is not None:
            if not self.update_publish_year(book, publish_year):
                return False
        if availability is not None:
            self.update_availability(book)
        self.save_books()
        return True

    def show_all_books(self) -> None:
        for book in self.books:
            book.display_book()

    def sort_by_title(self, reverse: bool) -> list[Book]:
        return sorted(
            self.books,
            key=lambda book:
                book.title,
                reverse=reverse
            )

    def sort_by_author(self, reverse: bool) -> list[Book]:
        return sorted(
            self.books,
            key=lambda book:
                book.author,
                reverse=reverse
            )

    def sort_by_isbn(self, reverse: bool) -> list[Book]:
        return sorted(
            self.books,
            key=lambda book:
                book.isbn,
                reverse=reverse
            )

    def sort_by_publish_year(self, reverse: bool) -> list[Book]:
        return sorted(
            self.books,
            key=lambda book:
                book.publish_year,
                reverse=reverse
            )

    def sort_by_availability(self, reverse: bool) -> list[Book]:
        return sorted(
            self.books,
            key=lambda book:
                book.available,
                reverse=reverse
            )

    def total_books(self) -> int:
        return len(self.books)

    def oldest_book(self) -> Book | None:
        if not self.books:
            return None
        return min(self.books, key=lambda book: book.publish_year)

    def newest_book(self) -> Book | None:
        if not self.books:
            return None
        return max(self.books, key=lambda book: book.publish_year)

    def total_available_books(self) -> int:
        return sum(book.available for book in self.books)

    def total_loaned_books(self) -> int:
        return self.total_books() - self.total_available_books()

    def borrow_book(self, book: Book) -> bool:
        if not book.available:
            return False
        book.available = False
        self.save_books()
        return True

    def return_book(self, book: Book) -> bool:
        if book.available:
            return False
        book.available = True
        self.save_books()
        return True
