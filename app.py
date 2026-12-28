from flask import Flask, render_template, request, redirect, url_for, abort
import sqlite3
import os

app = Flask(__name__)

DATABASE = "data/applications.db"

STATUSES = ["Applied", "Interview", "Offer", "Rejected", "Withdrawn"]


def get_db():
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row
    return connection


def init_db():
    os.makedirs("data", exist_ok=True)
    db = get_db()

    db.execute("""
        CREATE TABLE IF NOT EXISTS applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            company TEXT NOT NULL,
            position TEXT NOT NULL,
            location TEXT,
            application_date TEXT NOT NULL,
            status TEXT NOT NULL,
            deadline TEXT,
            job_link TEXT,
            interview_date TEXT
        )
    """)

    db.commit()
    db.close()


@app.route("/")
def index():
    db = get_db()
    status = request.args.get("status", "")

    if status in STATUSES:
        applications = db.execute(
            "SELECT * FROM applications WHERE status = ? ORDER BY id DESC",
            (status,)
        ).fetchall()
    else:
        applications = db.execute(
            "SELECT * FROM applications ORDER BY id DESC"
        ).fetchall()

    total = db.execute(
        "SELECT COUNT(*) FROM applications"
    ).fetchone()[0]

    interviews = db.execute(
        "SELECT COUNT(*) FROM applications WHERE status = 'Interview'"
    ).fetchone()[0]

    offers = db.execute(
        "SELECT COUNT(*) FROM applications WHERE status = 'Offer'"
    ).fetchone()[0]

    db.close()

    return render_template(
        "index.html",
        applications=applications,
        statuses=STATUSES,
        selected_status=status,
        total=total,
        interviews=interviews,
        offers=offers
    )


def get_form_data():
    company = request.form["company"].strip()
    position = request.form["position"].strip()
    location = request.form.get("location", "").strip()
    application_date = request.form["application_date"]
    status = request.form["status"]
    deadline = request.form.get("deadline", "")
    job_link = request.form.get("job_link", "").strip()
    interview_date = request.form.get("interview_date", "")

    if not company or not position or not application_date:
        abort(400, description="Required fields are missing.")

    if status not in STATUSES:
        abort(400, description="Invalid application status.")

    if job_link and not job_link.lower().startswith(("https://", "http://")):
        abort(400, description="Invalid job link.")

    return (
        company,
        position,
        location,
        application_date,
        status,
        deadline,
        job_link,
        interview_date
    )


@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        data = get_form_data()
        db = get_db()

        db.execute("""
            INSERT INTO applications
            (company, position, location, application_date,
             status, deadline, job_link, interview_date)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, data)

        db.commit()
        db.close()

        return redirect(url_for("index"))

    return render_template(
        "form.html",
        application=None,
        statuses=STATUSES
    )


@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    db = get_db()

    application = db.execute(
        "SELECT * FROM applications WHERE id = ?",
        (id,)
    ).fetchone()

    db.close()

    if application is None:
        abort(404)

    if request.method == "POST":
        data = get_form_data()
        db = get_db()

        db.execute("""
            UPDATE applications
            SET company = ?, position = ?, location = ?,
                application_date = ?, status = ?, deadline = ?,
                job_link = ?, interview_date = ?
            WHERE id = ?
        """, data + (id,))

        db.commit()
        db.close()

        return redirect(url_for("index"))

    return render_template(
        "form.html",
        application=application,
        statuses=STATUSES
    )


@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):
    db = get_db()

    db.execute(
        "DELETE FROM applications WHERE id = ?",
        (id,)
    )

    db.commit()
    db.close()

    return redirect(url_for("index"))


init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)