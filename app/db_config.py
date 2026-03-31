import sqlite3

DB_PATH = "student_db.sqlite"

def connect_db():
    try:
        conn = sqlite3.connect(DB_PATH)
        return conn
    except Exception as e:
        print("Database connection error:", e)
        return None