from flask import Flask, render_template, request, redirect
from database.db import SessionLocal, engine
from models.job import Job
from services.matching import match_score
from models.application import Application
# Create tables
Job.metadata.create_all(bind=engine)

app = Flask(__name__)

db = SessionLocal()


# ---------------- HOME ----------------
@app.route("/apply/<int:job_id>", methods=["POST"])
def apply(job_id):

    name = request.form["name"]
    skills = request.form["skills"]
    resume = request.form["resume"]

    application = Application(
        student_name=name,
        student_skills=skills,
        resume=resume,
        job_id=job_id
    )

    db.add(application)
    db.commit()

    return redirect("/student")
@app.route("/company/applicants/<int:job_id>")
def view_applicants(job_id):

    job = db.query(Job).filter(Job.id == job_id).first()

    applications = db.query(Application).filter(Application.job_id == job_id).all()

    results = []

    for app in applications:

        score = match_score(app.student_skills, job.skills)

        results.append({
            "name": app.student_name,
            "skills": app.student_skills,
            "resume": app.resume,
            "score": score
        })

    # sort best candidate first
    results.sort(key=lambda x: x["score"], reverse=True)

    return render_template(
        "applicants.html",
        applicants=results,
        job=job
    )
@app.route("/")
def home():
    return render_template("index.html")


# ---------------- STUDENT DASHBOARD ----------------

@app.route("/student")
def student():

    jobs = db.query(Job).all()

    results = []

    for job in jobs:
        results.append({
            "job": job,
            "score": None
        })

    return render_template("student.html", jobs=results)


# ---------------- COMPANY DASHBOARD ----------------

@app.route("/company")
def company():

    jobs = db.query(Job).all()

    return render_template("company.html", jobs=jobs)


# ---------------- POST JOB ----------------

@app.route("/post_job", methods=["POST"])
def post_job():

    title = request.form["title"]
    description = request.form["description"]
    skills = request.form["skills"]

    job = Job(
        title=title,
        description=description,
        skills=skills,
        company_id=1
    )

    db.add(job)
    db.commit()

    return redirect("/company")


# ---------------- SEARCH JOB (NLP MATCHING) ----------------

@app.route("/search_jobs", methods=["POST"])
def search_jobs():

    student_skill = request.form["skill"]

    jobs = db.query(Job).all()

    results = []

    for job in jobs:

        score = match_score(student_skill, job.skills)

        if score > 20:   # minimum threshold

            results.append({
                "job": job,
                "score": score
            })

    # sort by best match
    results.sort(key=lambda x: x["score"], reverse=True)

    return render_template("student.html", jobs=results)


# ---------------- TIPS PAGE ----------------

@app.route("/tips")
def tips():
    return render_template("tips.html")


# ---------------- RUN SERVER ----------------

if __name__ == "__main__":
    app.run(debug=True)