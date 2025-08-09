# navigation_stack.py

navigation_stack = []

def visit_page(page_name):
    navigation_stack.append(page_name)

def go_back():
    if navigation_stack:
        return navigation_stack.pop()
    return None

def current_page():
    if navigation_stack:
        return navigation_stack[-1]
    return 'Home'
