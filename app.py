from flask import Flask, render_template, request
app = Flask(__name__)
students = []
@app.route('/')
def home():
    return render_template('add.html')
@app.route('/add', methods=['POST'])
def add_student():
    name = request.form['name']
    age = request.form['age']
    course = request.form['course']
    department = request.form['department']
    students.append({'name': name, 'age': age, 'course': course, 'department': department})
    return render_template('index.html', students=students)

if __name__ == '__main__':
    app.run(debug=True)