from app.db_config import connect_db

def setup_database():
    conn = connect_db()
    cur = conn.cursor()

    # Create table
    cur.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        subject TEXT,
        marks INTEGER,
        grade TEXT
    );
    """)

    # Clear old data (optional for clean reruns)
    cur.execute("DELETE FROM students;")

    # Insert sample data
    students = [
        ('Alice', 'Math', 85, 'A'),
        ('Bob', 'Science', 78, 'B'),
        ('Charlie', 'History', 92, 'A'),
        ('David', 'Math', 65, 'C'),
        ('Eve', 'Science', 88, 'A'),
        ('Frank', 'English', 74, 'B'),
        ('Grace', 'Math', 91, 'A'),
        ('Helen', 'Science', 69, 'C')
    ]

    cur.executemany(
        "INSERT INTO students (name, subject, marks, grade) VALUES (?, ?, ?, ?)",
        students
    )

    conn.commit()
    cur.close()
    conn.close()

    print("Database and student data created successfully!")

if __name__ == "__main__":
    setup_database()