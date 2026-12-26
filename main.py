from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def welcome():
    return render_template('index.html')

@app.route("/index")
def index():
    return "Welcome to the index page"

if __name__ == "__main__":
    app.run(debug=True)