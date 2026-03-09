from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///placement.db'

db = SQLAlchemy(app)

# -------- DATABASE MODEL --------

class Student(db.Model):

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    password = db.Column(db.String(100))
    phone = db.Column(db.String(20))

# -------- ROUTES --------

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/register_student", methods=["GET","POST"])
def register_student():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        phone = request.form["phone"]

        student = Student(
            name=name,
            email=email,
            password=password,
            phone=phone
        )

        db.session.add(student)
        db.session.commit()

        return "Student Registered Successfully"

    return render_template("register_student.html")

# -------- CREATE DATABASE --------

with app.app_context():
    db.create_all()

# -------- RUN SERVER --------

if __name__ == "__main__":
    app.run(debug=True)