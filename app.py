from flask import Flask

app = Flask(__name__)

@app.route("/")
def welcome():
    return "Welcome to this Flask course. Hii everyone"

@app.route("/index")
def index():
    return "Welcome to my Index page"

if __name__ == "__main__":
    app.run(debug=True)