class Book:
    def __init__(
        self,
        title: str,
        author: str,
        isbn: int,
        publish_year: int,
        available: bool
                ):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.publish_year = publish_year
        self.available = available

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "publish_year": self.publish_year,
            "available": self.available,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Book":
        return cls(
            data["title"],
            data["author"],
            data["isbn"],
            data["publish_year"],
            data["available"],
        )

    def display_book(self) -> None:
        print("title:", self.title)
        print("author:", self.author)
        print("isbn:", self.isbn)
        print("publish_year:", self.publish_year)
        print("available:", self.available)
