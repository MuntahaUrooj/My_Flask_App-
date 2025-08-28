from flask import Flask, render_template, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = "secret123"  # flashing ke liye zaroori

@app.route("/login")
def login():
    flash("You have successfully logged in!", "success")
    return redirect("/")

@app.route("/")
def home():
    return render_template("index.html")
