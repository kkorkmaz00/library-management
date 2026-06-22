from database import get_connection
from datetime import date

# ── BOOKS ──────────────────────────────────────────
def add_book(title, author, year):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO books (title, author, year) VALUES (?, ?, ?)", (title, author, year))
    conn.commit()
    conn.close()

def list_books():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()
    conn.close()
    return books

def delete_book(book_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
    conn.commit()
    conn.close()

def update_book(book_id, title, author, year):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE books SET title=?, author=?, year=? WHERE id=?", (title, author, year, book_id))
    conn.commit()
    conn.close()

# ── MEMBERS ────────────────────────────────────────
def add_member(name, email):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO members (name, email) VALUES (?, ?)", (name, email))
    conn.commit()
    conn.close()

def list_members():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM members")
    members = cursor.fetchall()
    conn.close()
    return members

def delete_member(member_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM members WHERE id = ?", (member_id,))
    conn.commit()
    conn.close()

# ── BORROWINGS ─────────────────────────────────────
def borrow_book(book_id, member_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT available FROM books WHERE id = ?", (book_id,))
    book = cursor.fetchone()
    if not book or book[0] == 0:
        conn.close()
        return False
    today = date.today().isoformat()
    cursor.execute("INSERT INTO borrowings (book_id, member_id, borrow_date) VALUES (?, ?, ?)", (book_id, member_id, today))
    cursor.execute("UPDATE books SET available = 0 WHERE id = ?", (book_id,))
    conn.commit()
    conn.close()
    return True

def return_book(book_id):
    conn = get_connection()
    cursor = conn.cursor()
    today = date.today().isoformat()
    cursor.execute("UPDATE borrowings SET return_date = ? WHERE book_id = ? AND return_date IS NULL", (today, book_id))
    cursor.execute("UPDATE books SET available = 1 WHERE id = ?", (book_id,))
    conn.commit()
    conn.close()

def list_borrowings():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT borrowings.id, books.title, members.name, borrowings.borrow_date, borrowings.return_date
        FROM borrowings
        JOIN books ON borrowings.book_id = books.id
        JOIN members ON borrowings.member_id = members.id
    ''')
    result = cursor.fetchall()
    conn.close()
    return result