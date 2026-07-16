import mysql.connector
from mysql.connector import Error


def get_connection():
    """
    Creates and returns a MySQL database connection.
    Update host, user, password, and database as per your setup.
    """
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Password123",
            database="mydb",
            use_pure=True
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print("Error while connecting to MySQL:", e)
        return None