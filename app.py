from flask import Flask, render_template, request
from chatbot import get_response

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    bot_response = None
    user_input = None

    if request.method == "POST":
        user_input = request.form["query"]
        bot_response = get_response(user_input)

    return render_template("index.html", bot_response=bot_response, user_input=user_input)

if __name__ == "__main__":
    app.run(debug=True)

