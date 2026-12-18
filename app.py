"""
Student Management System - Simple CRUD project
Python + Flask + PostgreSQL / MySQL / SQLite + HTML

CRUD  =  Create, Read, Update, Delete
    Create -> INSERT  (add_student)
    Read   -> SELECT  (index)
    Update -> UPDATE  (edit_student)
    Delete -> DELETE  (delete_student)
"""

import os
import sqlite3
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, flash

try:
    import psycopg
    from psycopg.rows import dict_row
except ImportError:
    psycopg = None
    dict_row = None

try:
    import mysql.connector
except ImportError:
    mysql = None


def load_env(path=".env"):
    """Load KEY=VALUE pairs from a local .env file if present."""
    env_file = Path(__file__).resolve().parent / path
    if not env_file.exists():
        return
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_env()

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "student-management-secret-key")

STREAMS = ["Science", "Commerce", "Humanities"]

SEED_STUDENTS = [
    (1, "Ananya Sen", "A", "Science", 92),
    (2, "Rahul Das", "B", "Commerce", 78),
    (3, "Priya Ghosh", "A", "Humanities", 85),
    (4, "Aarav Chatterjee", "A", "Science", 94),
    (5, "Riya Mukherjee", "B", "Science", 88),
    (6, "Arjun Banerjee", "C", "Commerce", 76),
    (7, "Sneha Roy", "A", "Humanities", 89),
    (8, "Vikram Bose", "B", "Science", 81),
    (9, "Ishita Dutta", "C", "Commerce", 84),
    (10, "Rohan Sarkar", "A", "Science", 91),
    (11, "Meera Nair", "D", "Humanities", 87),
    (12, "Kabir Sharma", "B", "Commerce", 73),
    (13, "Diya Chakraborty", "A", "Science", 96),
    (14, "Siddharth Verma", "C", "Science", 79),
    (15, "Neha Verma", "B", "Humanities", 82),
    (16, "Aditya Patel", "A", "Commerce", 86),
    (17, "Tanvi Kulkarni", "D", "Science", 90),
    (18, "Karan Malhotra", "C", "Commerce", 69),
    (19, "Shreya Iyer", "A", "Science", 95),
    (20, "Nikhil Gupta", "B", "Commerce", 74),
    (21, "Pooja Deshmukh", "D", "Humanities", 83),
    (22, "Devansh Joshi", "A", "Science", 88),
    (23, "Aisha Khan", "B", "Humanities", 91),
    (24, "Pranav Reddy", "C", "Science", 84),
    (25, "Ritika Singh", "A", "Commerce", 79),
    (26, "Saurabh Mishra", "D", "Commerce", 67),
    (27, "Kavya Menon", "B", "Science", 93),
    (28, "Harshvardhan Rao", "C", "Science", 80),
    (29, "Simran Kaur", "A", "Humanities", 86),
    (30, "Abhishek Tiwari", "B", "Commerce", 72),
    (31, "Nandini Pillai", "D", "Science", 89),
    (32, "Varun Mehta", "C", "Commerce", 77),
    (33, "Tanya Agarwal", "A", "Humanities", 88),
    (34, "Yashwant Kumar", "B", "Science", 65),
    (35, "Sanya Kapoor", "D", "Commerce", 82),
    (36, "Mayank Saxena", "C", "Science", 85),
    (37, "Debolina Paul", "A", "Science", 97),
    (38, "Subham Mondal", "B", "Commerce", 71),
    (39, "Roshni Dey", "C", "Humanities", 84),
    (40, "Soumya Sen", "A", "Science", 90),
    (41, "Ankit Sinha", "D", "Commerce", 75),
    (42, "Swati Chatterjee", "B", "Humanities", 87),
    (43, "Gaurav Pandey", "C", "Science", 78),
    (44, "Madhurima Saha", "A", "Science", 92),
    (45, "Deepak Yadav", "D", "Commerce", 64),
    (46, "Suhani Jain", "B", "Commerce", 89),
    (47, "Tushar Bhatt", "C", "Science", 83),
    (48, "Arpita Halder", "A", "Humanities", 90),
    (49, "Ritesh Chowdhury", "B", "Science", 76),
    (50, "Komal Thakur", "D", "Humanities", 81),
    (51, "Sayan Mitra", "A", "Science", 93),
    (52, "Bhavna Joshi", "C", "Commerce", 80),
    (53, "Ayush Dubey", "B", "Science", 86),
]


def get_database_url():
    url = os.environ.get("DATABASE_URL") or os.environ.get("POSTGRES_URL")
    if url and url.startswith("postgres://"):
        url = url.replace("postgres://", "postgresql://", 1)
    return url


def get_backend():
    if get_database_url():
        return "postgres"
    if os.environ.get("DB_HOST"):
        return "mysql"
    return "sqlite"


def get_sqlite_path():
    custom = os.environ.get("SQLITE_DB_PATH")
    if custom:
        return custom
    if os.environ.get("VERCEL"):
        return "/tmp/students.db"
    return str(Path(__file__).resolve().parent / "students.db")


def get_connection():
    backend = get_backend()
    if backend == "postgres":
        if psycopg is None:
            raise RuntimeError("psycopg is required when DATABASE_URL is configured.")
        return psycopg.connect(get_database_url(), row_factory=dict_row)
    if backend == "mysql":
        if mysql is None:
            raise RuntimeError("mysql-connector-python is required when DB_HOST is configured.")
        return mysql.connector.connect(
            host=os.environ.get("DB_HOST", "localhost"),
            user=os.environ.get("DB_USER", "root"),
            password=os.environ.get("DB_PASSWORD", ""),
            database=os.environ.get("DB_NAME", "school_db"),
        )
    conn = sqlite3.connect(get_sqlite_path())
    conn.row_factory = sqlite3.Row
    return conn


_db_initialized = False


def ensure_db_ready():
    global _db_initialized
    backend = get_backend()
    if _db_initialized and (backend != "sqlite" or Path(get_sqlite_path()).exists()):
        return

    conn = get_connection()
    try:
        if backend == "postgres":
            with conn.cursor() as cur:
                cur.execute(
                    """
                    CREATE TABLE IF NOT EXISTS students (
                        id BIGINT GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
                        roll_no INTEGER NOT NULL UNIQUE,
                        name VARCHAR(100) NOT NULL,
                        section CHAR(1) NOT NULL,
                        stream VARCHAR(20) NOT NULL,
                        marks INTEGER NOT NULL
                    )
                    """
                )
                cur.execute("SELECT COUNT(*) AS total FROM students")
                if cur.fetchone()["total"] == 0:
                    cur.executemany(
                        "INSERT INTO students (roll_no, name, section, stream, marks) "
                        "VALUES (%s, %s, %s, %s, %s) ON CONFLICT (roll_no) DO NOTHING",
                        SEED_STUDENTS,
                    )
            conn.commit()
        elif backend == "sqlite":
            cur = conn.cursor()
            cur.execute(
                """
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    roll_no INTEGER NOT NULL UNIQUE,
                    name TEXT NOT NULL,
                    section TEXT NOT NULL,
                    stream TEXT NOT NULL,
                    marks INTEGER NOT NULL
                )
                """
            )
            cur.execute("SELECT COUNT(*) AS total FROM students")
            if cur.fetchone()["total"] == 0:
                cur.executemany(
                    "INSERT OR IGNORE INTO students (roll_no, name, section, stream, marks) "
                    "VALUES (?, ?, ?, ?, ?)",
                    SEED_STUDENTS,
                )
            conn.commit()
            cur.close()
        _db_initialized = True
    finally:
        conn.close()


def is_integrity_error(err):
    types = [sqlite3.IntegrityError]
    if psycopg is not None:
        types.append(psycopg.errors.UniqueViolation)
        types.append(psycopg.IntegrityError)
    if mysql is not None:
        types.append(mysql.connector.IntegrityError)
    return isinstance(err, tuple(types))


def make_cursor(conn, as_dict=False):
    backend = get_backend()
    if backend == "mysql":
        return conn.cursor(dictionary=as_dict)
    return conn.cursor()


def placeholder():
    return "?" if get_backend() == "sqlite" else "%s"


def read_form(form):
    """Read and check the data typed in the HTML form.
    Returns (data, error_message). error_message is None if all is OK."""
    roll_no = form.get("roll_no", "").strip()
    name = form.get("name", "").strip()
    section = form.get("section", "").strip().upper()
    stream = form.get("stream", "").strip()
    marks = form.get("marks", "").strip()

    if not (roll_no and name and section and stream and marks):
        return None, "Please fill in all the fields."
    if not (roll_no.isdigit() and marks.isdigit()):
        return None, "Roll number and marks must be numbers."
    if int(marks) > 100:
        return None, "Marks must be between 0 and 100."
    if stream not in STREAMS:
        return None, "Please choose a valid stream."
    if len(section) != 1 or not section.isalpha():
        return None, "Section must be a single letter (A, B, C ...)."

    return (int(roll_no), name, section, stream, int(marks)), None


# ---------------------------- READ ----------------------------
@app.route("/")
def index():
    ensure_db_ready()
    search = request.args.get("q", "").strip()
    backend = get_backend()
    p = placeholder()

    conn = get_connection()
    cur = make_cursor(conn, as_dict=True)
    try:
        if search:
            like = "%" + search + "%"
            if backend == "postgres":
                cur.execute(
                    f"SELECT * FROM students WHERE LOWER(name) LIKE LOWER({p}) "
                    f"OR CAST(roll_no AS TEXT) LIKE {p} ORDER BY roll_no",
                    (like, like),
                )
            elif backend == "mysql":
                cur.execute(
                    f"SELECT * FROM students WHERE name LIKE {p} "
                    f"OR CAST(roll_no AS CHAR) LIKE {p} ORDER BY roll_no",
                    (like, like),
                )
            else:
                cur.execute(
                    f"SELECT * FROM students WHERE name LIKE {p} "
                    f"OR CAST(roll_no AS TEXT) LIKE {p} ORDER BY roll_no",
                    (like, like),
                )
        else:
            cur.execute("SELECT * FROM students ORDER BY roll_no")
        students = cur.fetchall()
    finally:
        cur.close()
        conn.close()

    return render_template("index.html", students=students, search=search)


# --------------------------- CREATE ---------------------------
@app.route("/add", methods=["GET", "POST"])
def add_student():
    ensure_db_ready()
    if request.method == "POST":
        data, error = read_form(request.form)
        if error:
            flash(error, "error")
            return render_template("form.html", title="Add Student",
                                   student=request.form, streams=STREAMS)

        p = placeholder()
        conn = get_connection()
        cur = make_cursor(conn)
        try:
            cur.execute(
                f"INSERT INTO students (roll_no, name, section, stream, marks) "
                f"VALUES ({p}, {p}, {p}, {p}, {p})",
                data,
            )
            conn.commit()
            flash("Student added successfully!", "success")
            return redirect(url_for("index"))
        except Exception as err:
            if is_integrity_error(err):
                conn.rollback()
                flash("This roll number already exists.", "error")
                return render_template("form.html", title="Add Student",
                                       student=request.form, streams=STREAMS)
            raise
        finally:
            cur.close()
            conn.close()

    return render_template("form.html", title="Add Student",
                           student=None, streams=STREAMS)


# --------------------------- UPDATE ---------------------------
@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    ensure_db_ready()
    p = placeholder()
    conn = get_connection()
    cur = make_cursor(conn, as_dict=True)

    if request.method == "POST":
        data, error = read_form(request.form)
        if error:
            flash(error, "error")
            cur.close()
            conn.close()
            return render_template("form.html", title="Edit Student",
                                   student=request.form, streams=STREAMS)
        try:
            cur.execute(
                f"UPDATE students SET roll_no={p}, name={p}, section={p}, "
                f"stream={p}, marks={p} WHERE id={p}",
                data + (student_id,),
            )
            conn.commit()
            flash("Student updated successfully!", "success")
            return redirect(url_for("index"))
        except Exception as err:
            if is_integrity_error(err):
                conn.rollback()
                flash("This roll number already exists.", "error")
                return render_template("form.html", title="Edit Student",
                                       student=request.form, streams=STREAMS)
            raise
        finally:
            cur.close()
            conn.close()

    try:
        cur.execute(f"SELECT * FROM students WHERE id = {p}", (student_id,))
        student = cur.fetchone()
    finally:
        cur.close()
        conn.close()

    if student is None:
        flash("Student not found.", "error")
        return redirect(url_for("index"))

    return render_template("form.html", title="Edit Student",
                           student=student, streams=STREAMS)


# --------------------------- DELETE ---------------------------
@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    ensure_db_ready()
    p = placeholder()
    conn = get_connection()
    cur = make_cursor(conn)
    try:
        cur.execute(f"DELETE FROM students WHERE id = {p}", (student_id,))
        conn.commit()
    finally:
        cur.close()
        conn.close()
    flash("Student deleted.", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
