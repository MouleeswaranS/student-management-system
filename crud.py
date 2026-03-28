from db import get_db_connection

def add_student(name, roll_no, department, marks):
    """Add a new student to the database."""
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            query = "INSERT INTO students (name, roll_no, department, marks) VALUES (%s, %s, %s, %s)"
            cursor.execute(query, (name, roll_no, department, marks))
            conn.commit()
            return True, "Student added successfully!"
        except Exception as e:
            return False, str(e)
        finally:
            cursor.close()
            conn.close()
    return False, "Database connection failed"

def get_all_students():
    """Retrieve all students from the database."""
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM students")
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()
    return []

def search_students(query):
    """Search for students by name or roll number."""
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            sql = "SELECT * FROM students WHERE name LIKE %s OR roll_no LIKE %s"
            like_query = f"%{query}%"
            cursor.execute(sql, (like_query, like_query))
            return cursor.fetchall()
        finally:
            cursor.close()
            conn.close()
    return []

def get_student_by_id(student_id):
    """Get a single student by their ID."""
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("SELECT * FROM students WHERE id = %s", (student_id,))
            return cursor.fetchone()
        finally:
            cursor.close()
            conn.close()
    return None

def update_student(student_id, name, roll_no, department, marks):
    """Update an existing student's details."""
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            query = "UPDATE students SET name=%s, roll_no=%s, department=%s, marks=%s WHERE id=%s"
            cursor.execute(query, (name, roll_no, department, marks, student_id))
            conn.commit()
            return True, "Student updated successfully!"
        except Exception as e:
            return False, str(e)
        finally:
            cursor.close()
            conn.close()
    return False, "Database connection failed"

def delete_student(student_id):
    """Delete a student from the database."""
    conn = get_db_connection()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute("DELETE FROM students WHERE id = %s", (student_id,))
            conn.commit()
            return True, "Student deleted successfully!"
        except Exception as e:
            return False, str(e)
        finally:
            cursor.close()
            conn.close()
    return False, "Database connection failed"
