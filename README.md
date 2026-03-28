# Student Record Management System

A full-stack web application built with Python (Flask) and MySQL to manage student records, featuring a complete CRUD (Create, Read, Update, Delete) interface with a modern, responsive design.

## Features
- **View Records:** Dashboard to view all student records in a clean tabular format.
- **Search:** Search students seamlessly by name or roll number.
- **Add Students:** Form to register a new student with validation.
- **Update Records:** Edit existing student details.
- **Delete Records:** Safely remove a student record with confirmation.
- **User Experience:** Built with a modern UI, flash messages for feedback, and dynamic styling based on marks.

## Prerequisites
- Python 3.x
- MySQL Server

## Project Structure
- `app.py`: Main Flask application handling routing and HTTP requests.
- `db.py`: Database connection module.
- `crud.py`: Abstraction layer for all MySQL database interactions.
- `schema.sql`: SQL script to initialize the database and table.
- `requirements.txt`: Project dependencies.
- `templates/`: HTML structures using Jinja2 (`base.html`, `index.html`, `add.html`, `update.html`).
- `static/`: CSS styling (`style.css`).

## Setup Instructions

### 1. Database Setup
Ensure your MySQL server is running. You can create the necessary database and tables by running the provided SQL script:

```bash
mysql -u root -p < schema.sql
```

*Note: The `db.py` file assumes the MySQL user is `root` with no password (`''`). If your local setup uses a different username or password, please update them in the `get_db_connection()` function inside `e:\Student\db.py`.*

### 2. Environment Setup
It is recommended to use a Python virtual environment to manage dependencies:

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
Install Flask and the MySQL Connector from `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 4. Run the Application
Start the Flask development server:

```bash
python app.py
```

Open your web browser and navigate to `http://127.0.0.1:5000/` to start using the system.
