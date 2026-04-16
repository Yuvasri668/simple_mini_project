from flask import Flask, render_template, request

app = Flask(__name__)

history = []

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    global history

    num1 = request.form.get("num1")
    num2 = request.form.get("num2")
    operation = request.form.get("operation")

    try:
        n1 = float(num1)
        n2 = float(num2)

        if operation == "add":
            result = n1 + n2
        elif operation == "subtract":
            result = n1 - n2
        elif operation == "multiply":
            result = n1 * n2
        elif operation == "divide":
            if n2 == 0:
                result = "Cannot divide by zero"
            else:
                result = n1 / n2
        else:
            result = "Invalid Operation"

    except:
        result = "Invalid Input"

    calculation = {
        "num1": num1,
        "num2": num2,
        "operation": operation,
        "result": result
    }

    history.append(calculation)

    if len(history) > 5:
        history.pop(0)

    return render_template("result.html",
                           num1=num1,
                           num2=num2,
                           operation=operation,
                           result=result)


@app.route("/history")
def show_history():
    return render_template("history.html", history=history)

@app.route("/calculate", methods=["GET"])
def method_not_allowed():
    return "<h2>Method Not Allowed</h2>"

if __name__ == "__main__":
    app.run(debug=True)