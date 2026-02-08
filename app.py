from flask import Flask, render_template, request
import os

app = Flask(__name__)

def calculate_score(resume_text, keywords):
    score = 0
    missing = []

    for word in keywords:
        if word.lower() in resume_text.lower():
            score += 1
        else:
            missing.append(word)

    return score, missing

@app.route("/", methods=["GET", "POST"])
def index():
    score = None
    missing = []

    if request.method == "POST":
        resume_text = request.form["resume"]
        keywords = ["Python", "Data Structures", "Algorithms", "Flask", "SQL"]

        score, missing = calculate_score(resume_text, keywords)

    return render_template("index.html", score=score, missing=missing)

if __name__ == "__main__":
    app.run(debug=True)
