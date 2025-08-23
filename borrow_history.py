borrow_history = {}

def get_history(student_id):
    return borrow_history.get(student_id, [])

def add_to_history(student_id, record):
    if student_id in borrow_history:
        borrow_history[student_id].append(record)
    else:
        borrow_history[student_id] = [record]
