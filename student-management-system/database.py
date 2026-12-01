"""Database functions for the student management system."""
import sqlite3

DB_NAME = "student_management.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
    student_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    course TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()

def add_student(student_id, student_name, student_age, student_course):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO students (student_id, name, age, course) VALUES (?, ?, ?, ?)",
        (student_id, student_name, student_age, student_course)
    )
    conn.commit()
    conn.close()

def get_all_students():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_student(student_id):
    """Return one student row, or None if not found."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM students WHERE student_id = ?", (student_id,))
    row = cursor.fetchone()
    conn.close()
    return row  # None if not found

def update_student(student_id, field, value):
    if field not in ("name", "age", "course"):
        raise ValueError("Invalid Field")
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        F"UPDATE students SET {field}=? WHERE student_id = ?",
        (value, student_id),
    )
    conn.commit()
    conn.close()


def delete_student(student_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM students WHERE student_id = ?", (student_id,))
    conn.commit()
    conn.close()


