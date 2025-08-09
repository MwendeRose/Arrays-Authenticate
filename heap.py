class BookHeap:
    def __init__(self):
        self.heap = []

    def insert(self, book, count):
        title = book  
        self.heap.append((count, title))
        self._heapify_up(len(self.heap) - 1)

    def get_min(self):
        return self.heap[0] if self.heap else None

    def _heapify_up(self, index):
        parent = (index - 1) // 2
        if index > 0 and self.heap[index][0] < self.heap[parent][0]:
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            self._heapify_up(parent)
