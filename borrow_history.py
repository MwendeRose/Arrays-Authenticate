# borrow_history.py

borrow_history = {
    'student123': ['Python Basics'],
    'student456': [],
}

def get_history(student_id):
    return borrow_history.get(student_id, [])

def add_to_history(student_id, book_title):
    if student_id in borrow_history:
        borrow_history[student_id].append(book_title)
    else:
        borrow_history[student_id] = [book_title]
