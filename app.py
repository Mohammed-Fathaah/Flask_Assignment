from flask import Flask,render_template,request,redirect,url_for
from models import db,Student

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

#Routes

#list+filter
@app.route('/',methods=['GET'])
def index():
    selected_course = request.args.get("course")

    if selected_course:
        students = Student.query.filter_by(course=selected_course).all()
    else:
        students = Student.query.all()

    courses = ["Python","Java","Django","Flask","JavaScript"]

    return render_template("list_students.html",
                           students = students,
                           courses = courses,
                           selected_course = selected_course)

#Add Student
@app.route('/add',methods=['GET','POST'])
def add_student():
    if request.method == 'POST':
        new_student = Student(
            name=request.form['name'],
            email=request.form['email'],
            course=request.form['course'],
            age=request.form['age'],
        )
        db.session.add(new_student)
        db.session.commit()
        return redirect(url_for('index'))
    
    return render_template("add_student.html")

#Edit
@app.route('/edit/<int:id>',methods=['GET','POST'])
def edit_student(id):
    student = Student.query.get_or_404(id)

    if request.method == 'POST':
        student.name = request.form['name']
        student.email = request.form['email']
        student.course = request.form['course']
        student.age = request.form['age']

        db.session.commit()
        return redirect(url_for('index'))
    
    return render_template("edit_student.html",student=student)

#Delete
@app.route('/delete/<int:id>')
def delete_student(id):
    student = Student.query.get_or_404(id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)