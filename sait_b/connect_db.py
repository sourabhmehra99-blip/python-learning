import mysql.connector
def connect_db():
    conn = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "root",
        database = "a"
    )
    if conn.is_connected():
        print("connection created successfully")
        return conn
    else:
        print("connect not created")

connect_db()
