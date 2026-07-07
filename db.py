import mysql.connector;

def connect_db():
    connection = mysql.connector.connect(
        host = "localhost",
        username = "root",
        password = "",
        database = "student_management_system"
    )

    return connection