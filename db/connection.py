import mysql.connector
from mysql.connector import Error
import os
from dotenv import load_dotenv

load_dotenv()

def get_connection():
    """
    Establishes and returns a connection to the MySQL database.
    
    Returns:
        connection object or None if connection fails
    """
    try:
        connection = mysql.connector.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', 'Zdrzdr.141516'),
            database=os.getenv('DB_NAME', 'bookstore'),
            autocommit=False  
        )
        
        if connection.is_connected():
            print("Database connection established")
            return connection
            
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def close_connection(connection, cursor=None):
    """
    Safely closes database connections.
    
    Args:
        connection: Database connection object
        cursor: Cursor object (optional)
    """
    try:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()
            print("Database connection closed")
    except Error as e:
        print(f"Error closing connection: {e}")