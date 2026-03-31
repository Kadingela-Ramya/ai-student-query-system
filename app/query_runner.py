from app.db_config import connect_db

def run_query(sql_query):
    conn = connect_db()
    if not conn:
        return []

    try:
        cur = conn.cursor()
        cur.execute(sql_query)
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows
    except Exception as e:
        print("Query execution error:", e)
        return []