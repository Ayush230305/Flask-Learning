from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Temporary storage for student records
students_db = {
    101: {"name": "Aarav Sharma", "math": 88, "science": 92, "english": 85},
    102: {"name": "Priya Verma", "math": 42, "science": 38, "english": 45},
}

def calculate_result(math, science, english):
    total = math + science + english
    percentage = round((total / 300) * 100, 2)
    status = "PASS" if (percentage >= 50 and math >= 33 and science >= 33 and english >= 33) else "FAIL"
    
    if percentage >= 85:
        grade = "A+"
    elif percentage >= 70:
        grade = "A"
    elif percentage >= 50:
        grade = "B"
    else:
        grade = "F"
        
    return total, percentage, status, grade

# 1. Home Route: Handles both GET (show form) and POST (submit form)
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        roll_no = int(request.form["roll_no"])
        name = request.form["name"].strip()
        math = int(request.form["math"])
        science = int(request.form["science"])
        english = int(request.form["english"])

        students_db[roll_no] = {
            "name": name,
            "math": math,
            "science": science,
            "english": english
        }
        # Dynamic URL building using variable rule
        return redirect(url_for("student_detail", roll_no=roll_no))

    return render_template("home.html")

# 2. Variable Rule (int): Individual Student Report Card
@app.route("/student/<int:roll_no>")
def student_detail(roll_no):
    student = students_db.get(roll_no)
    if not student:
        return f"<h3>No student found with Roll No: {roll_no}</h3><a href='{url_for('home')}'>Go Back</a>", 404

    total, percentage, status, grade = calculate_result(
        student["math"], student["science"], student["english"]
    )
    return render_template(
        "student_detail.html",
        roll_no=roll_no,
        student=student,
        total=total,
        percentage=percentage,
        status=status,
        grade=grade
    )

# 3. Variable Rule (string): Filtered Dashboard ('all', 'pass', 'fail')
@app.route("/dashboard/<string:filter_type>")
def dashboard(filter_type):
    records = []
    for roll_no, data in students_db.items():
        total, percentage, status, grade = calculate_result(
            data["math"], data["science"], data["english"]
        )
        if filter_type == "all" or filter_type.upper() == status:
            records.append({
                "roll_no": roll_no,
                "name": data["name"],
                "percentage": percentage,
                "status": status,
                "grade": grade
            })

    return render_template("dashboard.html", records=records, current_filter=filter_type)

# 4. Delete Action using Dynamic URL Building
@app.route("/delete/<int:roll_no>", methods=["POST"])
def delete_student(roll_no):
    students_db.pop(roll_no, None)
    return redirect(url_for("dashboard", filter_type="all"))

if __name__ == "__main__":
    app.run(debug=True)