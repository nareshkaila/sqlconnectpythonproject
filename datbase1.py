import mysql.connector

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='12345678'
)

if conn.is_connected():
    print('connection established')

print(conn)

mycursor = conn.cursor()
mycursor.execute('show databases')
for x in mycursor:
    print(x)