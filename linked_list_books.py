# linked_list_books.py
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class BookList:
    def __init__(self):
        self.head = None

    def add_book(self, title):
        new_node = Node(title)
        new_node.next = self.head
        self.head = new_node

    def get_books(self):
        books = []
        current = self.head
        while current:
            books.append(current.data)
            current = current.next
        return books
