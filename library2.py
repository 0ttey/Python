books = []
users = []

class User:
    def __init__(self, firstname, lastname, email, phone, gender):
        self.firstname = firstname
        self.lastname = lastname
        self.email = email
        self.phone = phone
        self.gender = gender

# Book Class
class Book:
    def __init__(self, title, author_fullname, author_title, publisher_name, publisher_est_yr, production_year, serial_number, genre):
        self.title = title
        self.author = {
            "title": author_title,
            "fullname": author_fullname
        }
        self.publisher = {
            "name": publisher_name,
            "established": publisher_est_yr
        }
        self.production_year = production_year
        self.serial_number = serial_number
        self.genre = genre

# libraryUserClass
class LibraryUser(User):
    def __init__(self, firstname, lastname, email, phone, gender, user_id):
        super().__init__(firstname, lastname, email, phone, gender)
        self.user_id = user_id

# Staff Class
class Staff(User):
    def __init__(self):
        pass

    def addBook(self):
        title = input("Enter book title: ")
        author_fullname = input("Enter author's full name: ")
        author_title = input("Enter author's title (e.g. Dr., Prof.): ")
        publisher_name = input("Enter publisher name: ")
        publisher_est = input("Enter publisher's established year: ")
        production_year = input("Enter production year: ")
        serial_number = input("Enter unique serial number: ")
        genre = input("Enter book genre: ")

        new_book = Book(
            title,
            author_fullname,
            author_title,
            publisher_name,
            publisher_est,
            production_year,
            serial_number,
            genre
        )
        books.append(new_book)
        print(f"Book '{title}' added successfully.")

    def removeBook(self):
        serial = input("Enter serial number of the book to remove: ")
        for book in books:
            if book.serial_number == serial:
                books.remove(book)
                print(f"Book '{book.title}' with serial '{serial}' has been removed.")
                return
        print("No book found with that serial number.")

    def registerUser(self):
        firstname = input("Enter user's first name: ")
        lastname = input("Enter user's last name: ")
        email = input("Enter user's email: ")
        phone = input("Enter user's phone: ")
        gender = input("Enter user's gender: ")
        user_id = input("Assign a user ID: ")
        new_user = LibraryUser(firstname, lastname, email, phone, gender, user_id)
        users.append(new_user)
        if firstname =="" or lastname=="" or email == "" or phone == "" or gender=="" or user_id=="":
            print("User cannot be added, some details missing.")
        elif user_id>999 or user_id<111:
            print("Invalid User Id")
        elif phone>11111111111 or phone < 99999999999:
            print("Invalid phone number")
        elif not email.endswith("@gmail.com"):
            print("Invalid email")
        else: 
            print(f"User {firstname} {lastname} registered successfully with userID: {user_id}")

# searching class
class LibrarySearch:
    def searchByTitle(self, title):
        found = False
        for book in books:
            if book.title.lower() == title.lower():
                self.displayBook(book)
                found = True
        if not found:
            print("No book found with that title.")

    def searchByAuthor(self, author_name):
        found = False
        for book in books:
            if book.author["fullname"].lower() == author_name.lower():
                self.displayBook(book)
                found = True
        if not found:
            print("No books found by that author.")

    def searchByPublisher(self, publisher_name):
        found = False
        for book in books:
            if book.publisher["name"].lower() == publisher_name.lower():
                self.displayBook(book)
                found = True
        if not found:
            print("No books found by that publisher.")

    def searchByGenre(self, genre):
        found = False
        for book in books:
            if book.genre.lower() == genre.lower():
                self.displayBook(book)
                found = True
        if not found:
            print("No books found in that genre.")

    def displayBook(self, book):
        print(f"""
            Title: {book.title}
            Author: {book.author['title']} {book.author['fullname']}
            Publisher: {book.publisher['name']} (Est. {book.publisher['established']})
            Production Year: {book.production_year}
            Serial Number: {book.serial_number}
            Genre: {book.genre}
            """)


#the main app
class MainApp:
    def __init__(self):
        self.staff = Staff()
        self.search = LibrarySearch()

    def appMenu(self):
        print("Welcome to the Library System")
        print("What would you like to do?")
        print("1. Add a new book")
        print("2. Remove a book")
        print("3. Register a new user")
        print("4. Find book by title")
        print("5. Find book by author")
        print("6. Find book by publisher")
        print("7. Find book by genre")
        print("0. Exit")

    def startApp(self):
        while True:
            self.appMenu()
            choice = input("Enter your choice: ")
            match choice:
                case "1":
                    self.staff.addBook()
                case "2":
                    self.staff.removeBook()
                case "3":
                    self.staff.registerUser()
                case "4":
                    title = input("Enter the title: ")
                    self.search.searchByTitle(title)
                case "5":
                    author = input("Enter the author’s full name: ")
                    self.search.searchByAuthor(author)
                case "6":
                    publisher = input("Enter the publisher name: ")
                    self.search.searchByPublisher(publisher)
                case "7":
                    genre = input("Enter the genre: ")
                    self.search.searchByGenre(genre)
                case "0":
                    print("Goodbye!")
                    break
                case _:
                    print("Invalid option. Please try again.")


# start the app
App = MainApp()
App.startApp()
