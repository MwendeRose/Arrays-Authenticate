# borrow_queue.py
from collections import deque

borrow_queue = deque()

def add_request(student, book):
    borrow_queue.append((student, book))

def process_next():
    if borrow_queue:
        return borrow_queue.popleft()
    return None
