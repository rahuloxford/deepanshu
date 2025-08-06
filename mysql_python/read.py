import mysql.connector

mydb = mysql.connector.connect(host="localhost", user="root", database = "books", password="123456", auth_plugin="mysql_native_password")


cursor = mydb.cursor()

read_query = "SELECT * FROM books_issued"

cursor.execute(read_query)

result = cursor.fetchall()

for item in result:
    print(item)