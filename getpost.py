from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def welcome():
    return "Welcome to this Flask course. Hii everyone"

@app.route("/index", methods=['GET'])
def index():
    return "Welcome to my Index page"

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == "__main__":
    app.run(debug=True)