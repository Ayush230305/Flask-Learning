from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def welcome():
    return "Welcome to this Flask course. Hii everyone"

@app.route("/index", methods=['GET'])
def index():
    return "Welcome to my Index page"

@app.route('/form')
def show_form():
    return render_template('index1.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    return f"Form submitted! Hello {name}, your email is {email}."

if __name__ == "__main__":
    app.run(debug=True)