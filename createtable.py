import mysql.connector

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='12345678',database='pythondb'
)

mycursor = conn.cursor()
mycursor.execute('create a table student(name varchar(50),branch varchar(10),id int)')
