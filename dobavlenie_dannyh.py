"""Лабораторная № 7, вариант 6: среднее задание 2. Вставка данных в таблицу."""
import sqlite3
from pathlib import Path


# Файл базы создаётся рядом со скриптом.
DB_PATH = Path(__file__).resolve().parent / "studenty.db"


def main():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                grade INTEGER NOT NULL
            )
        """)
        students = [("Анна", 5), ("Иван", 4), ("Мария", 5)]
        conn.executemany("INSERT INTO students (name, grade) VALUES (?, ?)", students)
        # Контекстный менеджер сохранит изменения при успешном выходе.
        print("Добавлены записи:")
        for name, grade in students:
            print(f"{name}: {grade}")
    print(f"База данных: {DB_PATH}")


if __name__ == "__main__":
    main()
