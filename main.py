from flask import Flask, render_template
import book_list
import book_set
from borrow_queue import add_request
from view_stack import Stack
from heap import BookHeap
from BinaryTree import BookTree
from borrow_history import get_history

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/binarytree")
def binarytree():
    tree = BookTree()
    tree.insert("Python Basics")
    tree.insert("Data Structures")
    tree.insert("Algorithms")
    return "<h2>Binary Tree (Inorder Traversal)</h2><pre>" + str(tree.inorder()) + "</pre>"

@app.route("/booklist")
def booklist_route():
    books = book_list.get_books()
    return "<h2>Book List</h2><pre>" + str(books) + "</pre>"

@app.route("/bookset")
def bookset_route():
    if hasattr(book_set, "some_function"):
        return "<h2>Book Set</h2><pre>" + str(book_set.some_function()) + "</pre>"
    else:
        return "<h2>Book Set</h2><pre>No function defined in book_set.py</pre>"

@app.route("/borrowqueue")
def borrowqueue_route():
    return "<h2>Borrow Queue</h2><pre>Functionality coming soon...</pre>"

@app.route("/viewstack")
def viewstack_route():
    stack = Stack()
    stack.push("Python Basics")
    stack.push("Data Structures")
    return "<h2>View Stack</h2><pre>" + str(stack.items) + "</pre>"

@app.route("/linkedlist")
def linkedlist_route():
    return "<h2>Linked List</h2><pre>Linked list implementation here</pre>"

@app.route("/navigation")
def navigation_route():
    return "<h2>Navigation Stack</h2><pre>Navigation functionality coming soon...</pre>"

@app.route("/heap")
def heap_route():
    heap = BookHeap()
    heap.insert("Python Basics", 5)
    heap.insert("Data Structures", 3)
    heap.insert("Algorithms", 8)
    return "<h2>Heap (Min Element)</h2><pre>" + str(heap.get_min()) + "</pre>"

@app.route("/borrow_history")
def borrow_history_route():
    history = get_history("student1")  # Example
    return "<h2>Borrow History</h2><pre>" + str(history) + "</pre>"

if __name__ == "__main__":
    app.run(debug=True)
