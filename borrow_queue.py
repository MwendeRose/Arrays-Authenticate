from collections import deque
from datetime import datetime, timedelta

borrow_queue = deque()

def add_request(student_id, name, book_title):
    date_borrowed = datetime.now()
    return_date = date_borrowed + timedelta(days=7)
    borrow_queue.append({
        "student_id": student_id,
        "name": name,
        "book": book_title,
        "date_borrowed": date_borrowed.strftime("%Y-%m-%d"),
        "return_date": return_date.strftime("%Y-%m-%d"),
        "interest_earned": 0
    })

def process_next():
    if borrow_queue:
        return borrow_queue.popleft()
    return None

def get_queue():
    return list(borrow_queue)
