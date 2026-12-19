from connect_db import connect_db

def addemployee(name,salary):
    conn = connect_db()
    cursor = conn.cursor()
    values = (name,salary)
    query = "INSERT INTO Emplyees(empname,empsalary) values (%s,%s)"
    cursor.execute(query,values)
    conn.commit()
    cursor.close()
    conn.close()

addemployee("sourabh","9998899.00")