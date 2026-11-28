import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path

from flask import Flask, flash, redirect, render_template, request, url_for


ROOT = Path(__file__).resolve().parent
GRADES = ("A+", "A", "B+", "B", "C+", "C", "D", "F")


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY", "local-development-key"),
        DATABASE=os.environ.get("DATABASE_PATH", str(ROOT / "instance" / "schoolportal.db")),
    )
    if test_config:
        app.config.update(test_config)

    Path(app.config["DATABASE"]).parent.mkdir(parents=True, exist_ok=True)
    init_db(app)

    @app.get("/")
    def index():
        with connect_db(app) as db:
            totals = {
                "students": db.execute("SELECT COUNT(*) FROM students").fetchone()[0],
                "courses": db.execute("SELECT COUNT(*) FROM courses").fetchone()[0],
                "results": db.execute("SELECT COUNT(*) FROM results").fetchone()[0],
            }
            recent_results = db.execute(
                """
                SELECT students.first_name, students.last_name, courses.course_name,
                       results.grade, results.created_at
                FROM results
                JOIN students ON students.id = results.student_id
                JOIN courses ON courses.id = results.course_id
                ORDER BY results.id DESC
                LIMIT 5
                """
            ).fetchall()
        return render_template("home.html", totals=totals, recent_results=recent_results)

    @app.route("/students", methods=["GET", "POST"])
    def students():
        if request.method == "POST":
            first_name = request.form.get("first_name", "").strip()
            last_name = request.form.get("last_name", "").strip()
            email = request.form.get("email", "").strip()
            if not first_name or not last_name or "@" not in email:
                flash("Enter a first name, last name, and valid email address.", "error")
                return redirect(url_for("students"))
            try:
                with connect_db(app) as db:
                    db.execute(
                        "INSERT INTO students (first_name, last_name, email) VALUES (?, ?, ?)",
                        (first_name, last_name, email),
                    )
            except sqlite3.IntegrityError:
                flash("A student with that email address already exists.", "error")
            else:
                flash("Student added.", "success")
            return redirect(url_for("students"))

        with connect_db(app) as db:
            student_rows = db.execute(
                "SELECT id, first_name, last_name, email, date_registered "
                "FROM students ORDER BY last_name, first_name"
            ).fetchall()
        return render_template("students.html", students=student_rows)

    @app.route("/courses", methods=["GET", "POST"])
    def courses():
        if request.method == "POST":
            course_name = request.form.get("course_name", "").strip()
            course_code = request.form.get("course_code", "").strip().upper()
            if not course_name or not course_code:
                flash("Enter both a course name and course code.", "error")
                return redirect(url_for("courses"))
            try:
                with connect_db(app) as db:
                    db.execute(
                        "INSERT INTO courses (course_name, course_code) VALUES (?, ?)",
                        (course_name, course_code),
                    )
            except sqlite3.IntegrityError:
                flash("A course with that code already exists.", "error")
            else:
                flash("Course added.", "success")
            return redirect(url_for("courses"))

        with connect_db(app) as db:
            course_rows = db.execute(
                "SELECT id, course_name, course_code FROM courses ORDER BY course_name"
            ).fetchall()
        return render_template("courses.html", courses=course_rows)

    @app.route("/results", methods=["GET", "POST"])
    def results():
        if request.method == "POST":
            try:
                student_id = int(request.form.get("student_id", ""))
                course_id = int(request.form.get("course_id", ""))
            except ValueError:
                flash("Choose a student and course.", "error")
                return redirect(url_for("results"))

            grade = request.form.get("grade", "")
            if grade not in GRADES:
                flash("Choose a valid grade.", "error")
                return redirect(url_for("results"))
            try:
                with connect_db(app) as db:
                    db.execute(
                        "INSERT INTO results (student_id, course_id, grade) VALUES (?, ?, ?)",
                        (student_id, course_id, grade),
                    )
            except sqlite3.IntegrityError:
                flash("The selected student or course is no longer available.", "error")
            else:
                flash("Result recorded.", "success")
            return redirect(url_for("results"))

        with connect_db(app) as db:
            student_rows = db.execute(
                "SELECT id, first_name, last_name FROM students ORDER BY last_name, first_name"
            ).fetchall()
            course_rows = db.execute(
                "SELECT id, course_name, course_code FROM courses ORDER BY course_name"
            ).fetchall()
            result_rows = db.execute(
                """
                SELECT students.first_name, students.last_name, courses.course_name,
                       courses.course_code, results.grade, results.created_at
                FROM results
                JOIN students ON students.id = results.student_id
                JOIN courses ON courses.id = results.course_id
                ORDER BY results.id DESC
                """
            ).fetchall()
        return render_template(
            "results.html",
            students=student_rows,
            courses=course_rows,
            results=result_rows,
            grades=GRADES,
        )

    return app


@contextmanager
def connect_db(app):
    db = sqlite3.connect(app.config["DATABASE"])
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    try:
        with db:
            yield db
    finally:
        db.close()


def init_db(app):
    with connect_db(app) as db:
        db.executescript(
            """
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                date_registered TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            CREATE TABLE IF NOT EXISTS courses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                course_name TEXT NOT NULL,
                course_code TEXT NOT NULL UNIQUE
            );
            CREATE TABLE IF NOT EXISTS results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id INTEGER NOT NULL REFERENCES students(id),
                course_id INTEGER NOT NULL REFERENCES courses(id),
                grade TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            );
            """
        )
  

if __name__ == "__main__":
    create_app().run(debug=os.environ.get("FLASK_DEBUG") == "1")


