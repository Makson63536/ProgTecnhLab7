"""Лабораторная № 7, вариант 6: повышенное задание 4. Индекс и поиск."""
import sqlite3


def main():
    with sqlite3.connect(":memory:") as conn:
        conn.execute("CREATE TABLE books (id INTEGER PRIMARY KEY, title TEXT NOT NULL, author TEXT NOT NULL)")
        conn.executemany(
            "INSERT INTO books (title, author) VALUES (?, ?)",
            [("Война и мир", "Толстой"), ("Анна Каренина", "Толстой"),
             ("Преступление и наказание", "Достоевский")],
        )
        conn.execute("CREATE INDEX idx_books_author ON books(author)")

        author = "Толстой"
        query = "SELECT title, author FROM books WHERE author = ?"
        print(f"Книги автора {author}:")
        for title, found_author in conn.execute(query, (author,)):
            print(f"{title} — {found_author}")
        print("\nПлан запроса:")
        for row in conn.execute("EXPLAIN QUERY PLAN " + query, (author,)):
            print(row[3])


if __name__ == "__main__":
    main()
