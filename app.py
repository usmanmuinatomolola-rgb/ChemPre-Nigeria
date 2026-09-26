from flask import Flask, request
from chemistry_app import questions

app = Flask(__name__)


@app.route("/")
def home():
    return """
<h1>CHEMPREP NIGERIA</h1>

<h2>JAMB CHEMISTRY</h2>

<p>Prepare. Practice. Improve.</p>

<a href="/learn">Learn Chemistry</a>
<a href="/practice">Practice by Topic</a>
<button>JAMB Chemistry Mock</button>
"""


@app.route("/learn")
def learn():
    return """
    <h1>Learn Chemistry</h1>

    <p>Choose a topic to study.</p>

    <p>Matter</p>
    <p>Elements</p>
    <p>Atomic Structure</p>
    """
@app.route("/practice")
def practice():
    return """
    <h1>Practice by Topic</h1>

    <p>Choose a Chemistry topic to practice.</p>

    <p>Matter</p>
    <p>Elements</p>
    <p>Atomic Structure</p>
    """
@app.route("/mock")
def mock():
    return """
    <h1>JAMB Chemistry Mock</h1>

    <p>40 Chemistry questions</p>
    <p>Time: 40 minutes</p>

    <a href="/exam">Start Exam</a>
    """
@app.route("/exam/<int:question_number>", methods=["GET", "POST"])
def exam(question_number):
    answer = request.form.get("answer")
    print("Student answer:", answer)

    if question_number > 40:
        return "Exam finished"
    question = questions[question_number - 1]
    if question_number == 40:
        button = "Submit Exam"
    else:
        button = "Next"
        return """
    <h1>JAMB Chemistry Mock</h1>

    <h2>Question {} of 40</h2>

    <p>{}</p>

    <form action="/exam/{}" method="POST">

        <input type="radio" name="answer" value="A">
        {}
        <br><br>

        <input type="radio" name="answer" value="B">
        {}
        <br><br>

        <input type="radio" name="answer" value="C">
        {}
        <br><br>

        <input type="radio" name="answer" value="D">
        {}
        <br><br>

        <button type="submit">{}</button>

    </form>
    """.format(
        question_number,
        question["question"],
        question_number + 1,
        question["options"][0],
        question["options"][1],
        question["options"][2],
        question["options"][3],
        button
    )

if __name__ == "__main__":
    app.run(debug=True)