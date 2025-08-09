from flask import Flask, render_template, jsonify, request
from book_list import get_books
from borrow_history import get_history
from borrow_queue import add_request
from view_stack import Stack
from heap import BookHeap
from BinaryTree import BookTree

app = Flask(__name__)

# Load books
books = get_books()

# Initialize structures
book_stack = Stack()
book_heap = BookHeap()
book_tree = BookTree()

borrow_count = {
    "Python Basics": 5,
    "Data Structures": 3,
    "Algorithms": 8,
    "Flask Web Dev": 2
}

for title in books:
    book_stack.push(title)
    count = borrow_count.get(title, 0)
    book_heap.insert(title, count)
    book_tree.insert(title)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/books')
def api_books():
    return jsonify({
        "books": books,
        "stack_top": book_stack.peek(),
        "heap_min": book_heap.get_min(),
        "tree_inorder": book_tree.inorder()
    })

@app.route('/api/borrow', methods=['POST'])
def api_borrow():
    data = request.json
    student = data.get("student")
    book = data.get("book")
    add_request(student, book)
    return jsonify({"message": f"{student} requested {book}"})

@app.route('/api/history/<student_id>')
def api_history(student_id):
    history = get_history(student_id)
    return jsonify({"student_id": student_id, "history": history})

if __name__ == '__main__':
    app.run(debug=True)
