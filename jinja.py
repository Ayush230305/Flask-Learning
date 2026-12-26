from flask import Flask, redirect, url_for, render_template

app = Flask(__name__)

# 1. Variable Rule: Captures an integer from the URL
@app.route('/success/<int:score>')
def success(score):
    # Passes 'score' and 'status' to Jinja2 template
    return render_template('result.html', marks=score, status="PASSED")

@app.route('/fail/<int:score>')
def fail(score):
    return render_template('result.html', marks=score, status="FAILED")

# 2. Dynamic URL Building using url_for()
@app.route('/results/<int:marks>')
def results(marks):
    if marks >= 50:
        # Dynamically builds '/success/<marks>' using the function name 'success'
        return redirect(url_for('success', score=marks))
    else:
        # Dynamically builds '/fail/<marks>' using the function name 'fail'
        return redirect(url_for('fail', score=marks))

if __name__ == '__main__':
    app.run(debug=True)