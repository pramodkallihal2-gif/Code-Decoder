from flask import Flask, render_template, request
from ai_explainer import explain_code

app = Flask(__name__)

def check_python_code(code):
    try:
        compile(code, "<string>", "exec")
        return "Valid Python Code"
    except SyntaxError as e:
        return f"Syntax Error: {e}"

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""
    explanation = ""
    code = ""

    if request.method == "POST":

        uploaded_file = request.files.get("file")

        if uploaded_file and uploaded_file.filename != "":
            code = uploaded_file.read().decode("utf-8")
        else:
            code = request.form["code"]

        language = request.form["language"]

        if language == "Python":

            result = check_python_code(code)

            if "Valid" in result:
                explanation = explain_code(code)
            else:
                explanation = "Please fix syntax errors first."

    return render_template(
        "index.html",
        result=result,
        explanation=explanation,
        code=code
    )

if __name__ == "__main__":
    app.run(debug=True)