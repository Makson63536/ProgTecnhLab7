"""Лабораторная № 7, вариант 6: среднее задание 6.
Использование параметров SQL-запроса.
"""
import sqlite3


def main():
    # Временная база: при каждом запуске пример начинается с чистого листа.
    with sqlite3.connect(":memory:") as conn:
        conn.execute("CREATE TABLE students (id INTEGER PRIMARY KEY, name TEXT, grade INTEGER)")
        conn.executemany(
            "INSERT INTO students (name, grade) VALUES (?, ?)",
            [("Анна", 5), ("Иван", 4), ("Мария", 5)],
        )

        minimum = 5
        print(f"Студенты с оценкой не ниже {minimum}:")
        rows = conn.execute(
            "SELECT name, grade FROM students WHERE grade >= ? ORDER BY name",
            (minimum,),
        )
        for name, grade in rows:
            print(f"{name}: {grade}")


if __name__ == "__main__":
    main()
