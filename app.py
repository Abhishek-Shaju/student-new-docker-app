from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h2>Student Grade Evaluator</h2>
    <form action="/result" method="post">
        Student Name:<br>
        <input type="text" name="name"><br><br>

        Subject:<br>
        <input type="text" name="subject"><br><br>

        Marks:<br>
        <input type="number" name="marks"><br><br>

        <input type="submit" value="Evaluate">
    </form>
    """

@app.route("/result", methods=["POST"])
def result():
    name = request.form["name"]
    subject = request.form["subject"]
    marks = int(request.form["marks"])

    if marks >= 90:
        grade = "A+"
        message = "Excellent performance!"
    elif marks >= 75:
        grade = "A"
        message = "Very good work."
    elif marks >= 60:
        grade = "B"
        message = "Good, but there is room for improvement."
    elif marks >= 50:
        grade = "C"
        message = "You passed, but study more."
    else:
        grade = "F"
        message = "Failed. Please work harder."

    return f"""
    <h2>Evaluation Result</h2>
    <p><b>Name:</b> {name}</p>
    <p><b>Subject:</b> {subject}</p>
    <p><b>Marks:</b> {marks}</p>
    <p><b>Grade:</b> {grade}</p>
    <p><b>Feedback:</b> {message}</p>
    <br>
    <a href="/">Go Back</a>
    """

if __name__ == "__main__":
    app.run(port=5001)
