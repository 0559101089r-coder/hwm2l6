
import sqlite3

conn = sqlite3.connect('biblioteka.db')
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT,
        is_active INTEGER NOT NULL
    )
""")

cursor.execute("""
    INSERT INTO books (title, description, is_active)
    VALUES (?, ?, ?)
""", ("Вишнёвый сад", "Пьеса Антона Чехова", 1))

cursor.execute("SELECT * FROM books")
books = cursor.fetchall()
for book in books:
    print(book)

cursor.execute("""
    UPDATE books
    SET title = ?,
    description = ?, 
    is_active = ?
    WHERE id = ?
""", ("Вишнёвый сад", "Манга Акими Ёсида", 1, 1))

cursor.execute("""
      DELETE FROM books
      WHERE id = ?

""", (1,))

conn.commit()
conn.close()

