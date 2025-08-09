window.onload = () => {
    fetch('/api/books')
        .then(res => res.json())
        .then(data => {
            const bookList = document.getElementById("book-list");
            bookList.innerHTML = "<h2>Available Books:</h2><ul>" + 
                data.books.map(book => `<li>${book}</li>`).join("") + "</ul>";
            document.getElementById("stack-top").textContent = data.stack_top;
            document.getElementById("heap-min").textContent = data.heap_min;
            document.getElementById("tree-inorder").textContent = data.tree_inorder;
        });
};

function borrowBook() {
    const student = document.getElementById("studentName").value;
    const book = document.getElementById("bookTitle").value;

    fetch("/api/borrow", {
        method: "POST",
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ student, book })
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("borrow-status").textContent = data.message;
    });
}

function checkHistory() {
    const studentId = document.getElementById("studentId").value;
    fetch(`/api/history/${studentId}`)
        .then(res => res.json())
        .then(data => {
            const list = document.getElementById("history-list");
            list.innerHTML = "";
            if (data.history.length === 0) {
                list.innerHTML = "<li>No history found</li>";
            } else {
                data.history.forEach(item => {
                    const li = document.createElement("li");
                    li.textContent = item;
                    list.appendChild(li);
                });
            }
        });
}
