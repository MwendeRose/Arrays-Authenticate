# book_list.py

class Book:
    def __init__(self, title, author, year, borrow_count=0):
        self.title = title
        self.author = author
        self.year = year
        self.borrow_count = borrow_count

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "borrow_count": self.borrow_count
        }

# 📚 Book Categories
categories = {
    "Fiction": [
        Book("1984", "George Orwell", 1949),
        Book("Animal Farm", "George Orwell", 1945),
        Book("Brave New World", "Aldous Huxley", 1932)
    ],
    "Science": [
        Book("A Brief History of Time", "Stephen Hawking", 1988),
        Book("The Selfish Gene", "Richard Dawkins", 1976)
    ],
    "History": [
        Book("Guns, Germs, and Steel", "Jared Diamond", 1997),
        Book("Sapiens", "Yuval Noah Harari", 2011)
    ],
    "Programming": [
        Book("Clean Code", "Robert C. Martin", 2008),
        Book("Python Crash Course", "Eric Matthes", 2015)
    ]
}

# 🔍 Get all books categorized
def get_books():
    return {category: [book.to_dict() for book in books] for category, books in categories.items()}

# 🔍 Flatten all books into one list
def get_all_books():
    all_books = []
    for books in categories.values():
        all_books.extend(books)
    return all_books

# 🔺 Stack system (recently borrowed)
borrow_stack = []

def add_to_stack(title):
    borrow_stack.append(title)

def get_stack_top():
    return borrow_stack[-1] if borrow_stack else "Stack is empty"

# 🔻 Heap - get least borrowed
def get_most_borrowed():
    books = get_all_books()
    if not books:
        return None
    return min(books, key=lambda b: b.borrow_count).to_dict()

# 🌳 Binary tree simulation — alphabetical order
def get_inorder_titles():
    titles = [book.title for book in get_all_books()]
    return sorted(titles)

# 📖 Borrow a book
def borrow_book(title):
    for category_books in categories.values():
        for book in category_books:
            if book.title.lower() == title.lower():
                book.borrow_count += 1
                return f"{book.title} borrowed successfully."
    return "Book not found."
