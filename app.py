from flask import Flask, request, render_template

app = Flask(__name__)
feedbacks = []

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        feedback = request.form.get("feedback")
        if feedback:
            feedbacks.append(feedback)
    return render_template("index.html", feedbacks=feedbacks)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
