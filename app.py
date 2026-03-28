from flask import Flask, render_template, request, redirect, url_for, flash
import crud

app = Flask(__name__)
app.secret_key = 'super_secret_key' # For flash messages

@app.route('/')
def index():
    search_query = request.args.get('search')
    if search_query:
        students = crud.search_students(search_query)
    else:
        students = crud.get_all_students()
    return render_template('index.html', students=students, search_query=search_query)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        roll_no = request.form['roll_no']
        department = request.form['department']
        try:
            marks = int(request.form['marks'])
            if marks < 0 or marks > 100:
                flash("Marks must be between 0 and 100", "error")
                return render_template('add.html')
        except ValueError:
            flash("Marks must be an integer", "error")
            return render_template('add.html')
        
        if not name or not roll_no or not department:
            flash("All fields are required!", "error")
            return render_template('add.html')
            
        success, message = crud.add_student(name, roll_no, department, marks)
        if success:
            flash(message, "success")
            return redirect(url_for('index'))
        else:
            flash(message, "error")
    return render_template('add.html')

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    student = crud.get_student_by_id(id)
    if not student:
        flash("Student not found", "error")
        return redirect(url_for('index'))
        
    if request.method == 'POST':
        name = request.form['name']
        roll_no = request.form['roll_no']
        department = request.form['department']
        try:
            marks = int(request.form['marks'])
            if marks < 0 or marks > 100:
                flash("Marks must be between 0 and 100", "error")
                return render_template('update.html', student=student)
        except ValueError:
            flash("Marks must be an integer", "error")
            return render_template('update.html', student=student)
            
        success, message = crud.update_student(id, name, roll_no, department, marks)
        if success:
            flash(message, "success")
            return redirect(url_for('index'))
        else:
            flash(message, "error")
            
    return render_template('update.html', student=student)

@app.route('/delete/<int:id>')
def delete(id):
    success, message = crud.delete_student(id)
    if success:
        flash(message, "success")
    else:
        flash(message, "error")
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
