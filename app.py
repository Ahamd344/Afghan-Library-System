import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3


# =========================================================
# DATABASE
# =========================================================

connection = sqlite3.connect("library.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id TEXT UNIQUE NOT NULL,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    category TEXT,
    language TEXT,
    year TEXT,
    shelf TEXT,
    status TEXT DEFAULT 'Available'
)
""")

connection.commit()


# =========================================================
# COLORS
# =========================================================

BACKGROUND = "#F5F7FA"
HEADER = "#1F3A5F"
BUTTON = "#2E6F95"
TEXT = "#1F2937"
LIGHT_TEXT = "#6B7280"
WHITE = "#FFFFFF"


# =========================================================
# MAIN WINDOW
# =========================================================

app = tk.Tk()

app.title("Afghan Library Management System")
app.geometry("1150x700")
app.minsize(1000, 600)
app.configure(bg=BACKGROUND)


# =========================================================
# BOOK ID GENERATOR
# =========================================================

def generate_book_id():

    cursor.execute("""
        SELECT id
        FROM books
        ORDER BY id DESC
        LIMIT 1
    """)

    result = cursor.fetchone()

    if result is None:
        number = 1
    else:
        number = result[0] + 1

    return f"AFG-{number:04d}"


# =========================================================
# ADD BOOK
# =========================================================

def add_book():

    book_window = tk.Toplevel(app)

    book_window.title("Add New Book")
    book_window.geometry("550x650")
    book_window.configure(bg=BACKGROUND)

    book_window.resizable(False, False)

    # Title

    tk.Label(
        book_window,
        text="Add New Book",
        font=("Arial", 22, "bold"),
        bg=BACKGROUND,
        fg=HEADER
    ).pack(pady=(25, 20))

    # ---------------- TITLE ----------------

    tk.Label(
        book_window,
        text="Book Title",
        font=("Arial", 11, "bold"),
        bg=BACKGROUND,
        fg=TEXT
    ).pack()

    title_entry = tk.Entry(
        book_window,
        width=45,
        font=("Arial", 12)
    )

    title_entry.pack(pady=(5, 12))

    # ---------------- AUTHOR ----------------

    tk.Label(
        book_window,
        text="Author",
        font=("Arial", 11, "bold"),
        bg=BACKGROUND,
        fg=TEXT
    ).pack()

    author_entry = tk.Entry(
        book_window,
        width=45,
        font=("Arial", 12)
    )

    author_entry.pack(pady=(5, 12))

    # ---------------- CATEGORY ----------------

    tk.Label(
        book_window,
        text="Category",
        font=("Arial", 11, "bold"),
        bg=BACKGROUND,
        fg=TEXT
    ).pack()

    category_entry = tk.Entry(
        book_window,
        width=45,
        font=("Arial", 12)
    )

    category_entry.pack(pady=(5, 12))

    # ---------------- LANGUAGE ----------------

    tk.Label(
        book_window,
        text="Language",
        font=("Arial", 11, "bold"),
        bg=BACKGROUND,
        fg=TEXT
    ).pack()

    language_entry = tk.Entry(
        book_window,
        width=45,
        font=("Arial", 12)
    )

    language_entry.pack(pady=(5, 12))

    # ---------------- YEAR ----------------

    tk.Label(
        book_window,
        text="Publication Year",
        font=("Arial", 11, "bold"),
        bg=BACKGROUND,
        fg=TEXT
    ).pack()

    year_entry = tk.Entry(
        book_window,
        width=45,
        font=("Arial", 12)
    )

    year_entry.pack(pady=(5, 12))

    # ---------------- SHELF ----------------

    tk.Label(
        book_window,
        text="Shelf / Location",
        font=("Arial", 11, "bold"),
        bg=BACKGROUND,
        fg=TEXT
    ).pack()

    shelf_entry = tk.Entry(
        book_window,
        width=45,
        font=("Arial", 12)
    )

    shelf_entry.pack(pady=(5, 20))

    # =====================================================
    # SAVE BOOK
    # =====================================================

    def save_book():

        title = title_entry.get().strip()
        author = author_entry.get().strip()
        category = category_entry.get().strip()
        language = language_entry.get().strip()
        year = year_entry.get().strip()
        shelf = shelf_entry.get().strip()

        # Required information

        if title == "":
            messagebox.showwarning(
                "Missing Information",
                "Please enter the book title."
            )
            return

        if author == "":
            messagebox.showwarning(
                "Missing Information",
                "Please enter the author."
            )
            return

        # Generate ID

        book_id = generate_book_id()

        # Save to database

        cursor.execute("""
            INSERT INTO books
            (
                book_id,
                title,
                author,
                category,
                language,
                year,
                shelf,
                status
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            book_id,
            title,
            author,
            category,
            language,
            year,
            shelf,
            "Available"
        ))

        connection.commit()

        messagebox.showinfo(
            "Book Added",
            f"Book added successfully!\n\n"
            f"Book ID: {book_id}\n"
            f"Location: {shelf}"
        )

        book_window.destroy()

        show_all_books()

    # Save button

    tk.Button(
        book_window,
        text="Save Book",
        font=("Arial", 12, "bold"),
        width=22,
        height=2,
        bg=BUTTON,
        fg=WHITE,
        activebackground=HEADER,
        activeforeground=WHITE,
        relief="flat",
        cursor="hand2",
        command=save_book
    ).pack(pady=10)


# =========================================================
# DISPLAY BOOKS
# =========================================================

def display_books(books):

    # Remove old rows

    for item in book_table.get_children():
        book_table.delete(item)

    # Add new rows

    for book in books:

        book_id = book[0]
        title = book[1]
        author = book[2]
        category = book[3]
        language = book[4]
        year = book[5]
        shelf = book[6]
        status = book[7]

        book_table.insert(
            "",
            tk.END,
            values=(
                book_id,
                title,
                author,
                category,
                language,
                year,
                shelf,
                status
            )
        )


# =========================================================
# SHOW ALL BOOKS
# =========================================================

def show_all_books():

    cursor.execute("""
        SELECT
            book_id,
            title,
            author,
            category,
            language,
            year,
            shelf,
            status
        FROM books
        ORDER BY id
    """)

    books = cursor.fetchall()

    display_books(books)


# =========================================================
# SEARCH BOOKS
# =========================================================

def search_books():

    search_text = search_entry.get().strip()

    if search_text == "":
        show_all_books()
        return

    search_pattern = f"%{search_text}%"

    cursor.execute("""
        SELECT
            book_id,
            title,
            author,
            category,
            language,
            year,
            shelf,
            status
        FROM books

        WHERE book_id LIKE ?
        OR title LIKE ?
        OR author LIKE ?
        OR category LIKE ?
        OR language LIKE ?

        ORDER BY id
    """, (
        search_pattern,
        search_pattern,
        search_pattern,
        search_pattern,
        search_pattern
    ))

    books = cursor.fetchall()

    display_books(books)

    if len(books) == 0:

        messagebox.showinfo(
            "No Results",
            "No books were found."
        )


# =========================================================
# DELETE BOOK
# =========================================================

def delete_book():

    selected = book_table.selection()

    if not selected:

        messagebox.showwarning(
            "No Selection",
            "Please select a book first."
        )

        return

    selected_item = book_table.item(selected[0])

    book_id = selected_item["values"][0]

    confirmation = messagebox.askyesno(
        "Delete Book",
        f"Are you sure you want to delete {book_id}?"
    )

    if confirmation:

        cursor.execute(
            "DELETE FROM books WHERE book_id = ?",
            (book_id,)
        )

        connection.commit()

        show_all_books()

        messagebox.showinfo(
            "Deleted",
            "Book deleted successfully."
        )


# =========================================================
# HEADER
# =========================================================

header = tk.Frame(
    app,
    bg=HEADER,
    height=100
)

header.pack(fill="x")

header.pack_propagate(False)


tk.Label(
    header,
    text="Afghan Library Management System",
    font=("Arial", 25, "bold"),
    bg=HEADER,
    fg=WHITE
).pack(pady=28)


# =========================================================
# CONTROL AREA
# =========================================================

control_frame = tk.Frame(
    app,
    bg=BACKGROUND
)

control_frame.pack(
    fill="x",
    padx=25,
    pady=20
)


# =========================================================
# ADD BOOK BUTTON
# =========================================================

tk.Button(
    control_frame,
    text="+ Add Book",
    font=("Arial", 11, "bold"),
    width=15,
    height=2,
    bg=BUTTON,
    fg=WHITE,
    activebackground=HEADER,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    command=add_book
).pack(side="left")


# =========================================================
# SEARCH
# =========================================================

tk.Label(
    control_frame,
    text="Search:",
    font=("Arial", 11, "bold"),
    bg=BACKGROUND,
    fg=TEXT
).pack(
    side="left",
    padx=(40, 8)
)


search_entry = tk.Entry(
    control_frame,
    width=35,
    font=("Arial", 11)
)

search_entry.pack(
    side="left"
)


tk.Button(
    control_frame,
    text="Search",
    font=("Arial", 11, "bold"),
    width=10,
    bg=BUTTON,
    fg=WHITE,
    activebackground=HEADER,
    activeforeground=WHITE,
    relief="flat",
    cursor="hand2",
    command=search_books
).pack(
    side="left",
    padx=8
)


# =========================================================
# SHOW ALL BUTTON
# =========================================================

tk.Button(
    control_frame,
    text="Show All",
    font=("Arial", 11),
    width=10,
    command=show_all_books
).pack(
    side="left",
    padx=5
)


# =========================================================
# DELETE BUTTON
# =========================================================

tk.Button(
    control_frame,
    text="Delete",
    font=("Arial", 11),
    width=10,
    bg="#A94442",
    fg=WHITE,
    relief="flat",
    cursor="hand2",
    command=delete_book
).pack(
    side="right"
)


# =========================================================
# BOOK TABLE
# =========================================================

table_frame = tk.Frame(
    app,
    bg=BACKGROUND
)

table_frame.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=(0, 20)
)


columns = (
    "Book ID",
    "Title",
    "Author",
    "Category",
    "Language",
    "Year",
    "Shelf",
    "Status"
)


book_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)


# Column headings

for column in columns:

    book_table.heading(
        column,
        text=column
    )


# Column widths

book_table.column(
    "Book ID",
    width=90
)

book_table.column(
    "Title",
    width=220
)

book_table.column(
    "Author",
    width=160
)

book_table.column(
    "Category",
    width=140
)

book_table.column(
    "Language",
    width=90
)

book_table.column(
    "Year",
    width=70
)

book_table.column(
    "Shelf",
    width=100
)

book_table.column(
    "Status",
    width=100
)


# =========================================================
# SCROLLBAR
# =========================================================

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=book_table.yview
)

book_table.configure(
    yscrollcommand=scrollbar.set
)


book_table.pack(
    side="left",
    fill="both",
    expand=True
)

scrollbar.pack(
    side="right",
    fill="y"
)


# =========================================================
# FOOTER
# =========================================================

tk.Label(
    app,
    text="Afghan Library System • Local Database",
    font=("Arial", 9),
    bg=BACKGROUND,
    fg=LIGHT_TEXT
).pack(
    pady=(0, 10)
)


# =========================================================
# START APPLICATION
# =========================================================

show_all_books()

app.mainloop()


# =========================================================
# CLOSE DATABASE WHEN APP ENDS
# =========================================================

connection.close()