import mysql.connector
from mysql.connector import Error

def get_db_connection():
    """Establishes and returns a connection to the MySQL database."""
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='Root007@',
            database='student_db'
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
        return None


# ✅ OUTSIDE function
if __name__ == "__main__":
    conn = get_db_connection()
    if conn:
        print("✅ Connected successfully!")
    else:
        print("❌ Connection failed")