"""MySQL repository layer. All user values are passed as SQL parameters."""
from contextlib import contextmanager
import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

@contextmanager
def connection():
    conn = mysql.connector.connect(**DB_CONFIG)
    try:
        yield conn
    finally:
        conn.close()

def query(sql, params=(), *, many=False):
    with connection() as conn:
        cur = conn.cursor(dictionary=True)
        try:
            cur.execute(sql, params)
            return cur.fetchall() if many else cur.fetchone()
        finally:
            cur.close()

def execute(sql, params=(), *, batch=False):
    with connection() as conn:
        cur = conn.cursor()
        try:
            if batch:
                cur.executemany(sql, params)
            else:
                cur.execute(sql, params)
            result = cur.lastrowid
            conn.commit()
            return result
        except Exception:
            conn.rollback()
            raise
        finally:
            cur.close()

def test_connection():
    try:
        result = query("SELECT VERSION() AS version")
        return True, result["version"]
    except Error as exc:
        return False, str(exc)

def get_students(search="", course_id=None):
    sql = """SELECT s.student_id,s.name,s.age,s.gender,s.phone,s.email,s.city,s.course_id,
             s.admission_date,c.course_name FROM students s LEFT JOIN courses c ON c.course_id=s.course_id
             WHERE (%s='' OR s.name LIKE %s OR s.email LIKE %s OR s.city LIKE %s)
             AND (%s IS NULL OR s.course_id=%s) ORDER BY s.student_id DESC"""
    term = f"%{search}%"
    return query(sql, (search, term, term, term, course_id, course_id), many=True)

def dashboard_stats():
    return query("""SELECT (SELECT COUNT(*) FROM students) total_students,
      (SELECT COUNT(*) FROM courses) total_courses,
      (SELECT COALESCE(AVG(obtained_marks/NULLIF(total_marks,0)*100),0) FROM marks) average_marks,
      (SELECT COALESCE(100*SUM(status='Present')/NULLIF(COUNT(*),0),0) FROM attendance) attendance_rate""")

def dataframe(sql, params=()):
    import pandas as pd
    return pd.DataFrame(query(sql, params, many=True))
