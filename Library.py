class Book:
    def __init__(self, title, author_title, author_name, pub_name, pub_est, production_year, serial_number, genre):
        self.title = title
        self.author_title = author_title
        self.author_name = author_name
        self.pub_name = pub_name
        self.pub_est = pub_est
        self.production_year = production_year
        self.serial_number = serial_number
        self.genre = genre

    def to_dict(self):
        return {
            "title": self.title,
            "author": {
                "title": self.author_title,
                "full_name": self.author_name
            },
            "pub": {
                "name": self.pub_name,
                "est_year": self.pub_est
            },
            "production_year": self.production_year,
            "serial_number": self.serial_number,
            "genre": self.genre
        }


class User:
    def __init__(self, user_id, full_name):
        self.user_id = user_id
        self.full_name = full_name

    def to_dict(self):
        return {
            "user_id": self.user_id,
            "full_name": self.full_name
        }


class LibrarySystem:
    def __init__(self):
        self.books = []
        self.users = {}

    # Add book
    def add_book(self, book):
        self.books.append(book)

    # Remove book
    def remove_book(self, serial_number):
        for book in self.books:
            if book.serial_number == serial_number:
                self.books.remove(book)
                return True
        return False

    # Search by title
    def find_by_title(self, title):
        return [b.to_dict() for b in self.books if b.title.lower() == title.lower()]

    # Search by author
    def find_by_author(self, author_name):
        return [b.to_dict() for b in self.books if b.author_name.lower() == author_name.lower()]

    # Search by pub
    def find_by_pub(self, pub_name):
        return [b.to_dict() for b in self.books if b.pub_name.lower() == pub_name.lower()]

    # Search by genre
    def find_by_genre(self, genre):
        return [b.to_dict() for b in self.books if b.genre.lower() == genre.lower()]

    # Register user
    def register_user(self, user_id, full_name):
        if user_id not in self.users:
            self.users[user_id] = User(user_id, full_name)
            return True
        return False


# Example usage
library = LibrarySystem()

# Add books
book1 = Book("The Great Gatsby", "Mr.", "F. Scott Fitzgerald", "Scribner", 1846, 1925, "SN001", "Novel")
book2 = Book("1984", "Mr.", "George Orwell", "Secker & Warburg", 1935, 1949, "SN002", "Dystopian")

library.add_book(book1)
library.add_book(book2)

# Register user
library.register_user("U001", "Alice Johnson")

# Find books
print("Find by Title:", library.find_by_title("1984"))
print("Find by Author:", library.find_by_author("George Orwell"))
print("Find by pub:", library.find_by_pub("Scribner"))
print("Find by Genre:", library.find_by_genre("Novel"))

# Remove a book
library.remove_book("SN001")
print("Books after removal:", [b.to_dict() for b in library.books])