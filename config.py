# config.py
import mysql.connector
from mysql.connector import Error

def get_db_connection():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",               # change if your MySQL username differs
            password="NIRMAANp",  # replace with your actual MySQL password
            database="blood_donation_project_v2"
        )
        if conn.is_connected():
            print("✅ Connected to MySQL Database Successfully!")
            return conn
    except Error as e:
        print(f"❌ Database connection failed: {e}")
        return None
