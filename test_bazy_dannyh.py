"""Лабораторная № 7, вариант 6: повышенное задание 10. Unit-тесты SQLite."""
import sqlite3
import unittest


class TestDatabase(unittest.TestCase):
    def setUp(self):
        # Для каждого теста создаётся отдельная чистая база в памяти.
        self.conn = sqlite3.connect(":memory:")
        self.conn.execute("""
            CREATE TABLE students (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                grade INTEGER NOT NULL CHECK (grade BETWEEN 2 AND 5)
            )
        """)
        self.conn.execute("INSERT INTO students VALUES (?, ?, ?)", (1, "Анна", 5))
        self.conn.commit()

    def tearDown(self):
        self.conn.close()

    def test_insert_and_select(self):
        self.conn.execute("INSERT INTO students VALUES (?, ?, ?)", (2, "Иван", 4))
        row = self.conn.execute("SELECT name, grade FROM students WHERE id = ?", (2,)).fetchone()
        self.assertEqual(row, ("Иван", 4))

    def test_update(self):
        self.conn.execute("UPDATE students SET grade = ? WHERE id = ?", (4, 1))
        grade = self.conn.execute("SELECT grade FROM students WHERE id = ?", (1,)).fetchone()
        self.assertEqual(grade, (4,))

    def test_delete(self):
        self.conn.execute("DELETE FROM students WHERE id = ?", (1,))
        row = self.conn.execute("SELECT * FROM students WHERE id = ?", (1,)).fetchone()
        self.assertIsNone(row)

    def test_invalid_grade(self):
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute("INSERT INTO students VALUES (?, ?, ?)", (2, "Иван", 6))

    def test_rollback(self):
        self.conn.execute("DELETE FROM students WHERE id = ?", (1,))
        self.conn.rollback()
        row = self.conn.execute("SELECT name FROM students WHERE id = ?", (1,)).fetchone()
        self.assertEqual(row, ("Анна",))


if __name__ == "__main__":
    unittest.main(verbosity=2)
