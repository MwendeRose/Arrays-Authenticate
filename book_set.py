# book_set.py

book_titles = set()

def add_book_title(title):
    if title in book_titles:
        return False  # Already exists
    book_titles.add(title)
    return True

def is_book_present(title):
    return title in book_titles
