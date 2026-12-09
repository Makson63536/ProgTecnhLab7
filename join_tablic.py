"""Лабораторная № 7, вариант 6: среднее задание 8. Соединение таблиц JOIN."""
import sqlite3


def main():
    with sqlite3.connect(":memory:") as conn:
        conn.execute("PRAGMA foreign_keys = ON")
        conn.execute("CREATE TABLE groups (id INTEGER PRIMARY KEY, name TEXT NOT NULL)")
        conn.execute("""
            CREATE TABLE students (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                group_id INTEGER NOT NULL REFERENCES groups(id)
            )
        """)
        conn.executemany("INSERT INTO groups VALUES (?, ?)", [(1, "ИВТ-1"), (2, "ИВТ-2")])
        conn.executemany(
            "INSERT INTO students VALUES (?, ?, ?)",
            [(1, "Анна", 1), (2, "Иван", 2), (3, "Мария", 1)],
        )
        print("Студенты и их группы:")
        rows = conn.execute("""
            SELECT students.name, groups.name
            FROM students
            JOIN groups ON students.group_id = groups.id
            ORDER BY students.id
        """)
        for student, group in rows:
            print(f"{student} — {group}")


if __name__ == "__main__":
    main()
