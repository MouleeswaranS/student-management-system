import mysql.connector
from mysql.connector import Error

def init_db():
    try:
        # Connect to MySQL server
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='Root007@'
        )
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Read schema.sql
            with open('schema.sql', 'r') as f:
                schema_commands = f.read().split(';')
                
            # Drop the wrong table created by the user
            cursor.execute("DROP TABLE IF EXISTS student_db.students")
            
            for command in schema_commands:
                if command.strip():
                    cursor.execute(command)
            
            connection.commit()
            print("Database and tables initialized successfully based on schema.sql.")
            
    except Error as e:
        print(f"Error: {e}")
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()

if __name__ == '__main__':
    init_db()
