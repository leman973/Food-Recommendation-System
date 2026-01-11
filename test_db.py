import mysql.connector
from mysql.connector import Error

def test_db_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="grexn#1234",
            database="dish",
            connection_timeout=5
        )
        if conn.is_connected():
            print("✅ Connection successful!")
            db_Info = conn.get_server_info()
            print(f"MySQL Server version: {db_Info}")
            conn.close()
        else:
            print("❌ Failed to connect to database.")
    except Error as e:
        print(f"❌ Database Connection Error: {e}")

if __name__ == "__main__":
    test_db_connection()





