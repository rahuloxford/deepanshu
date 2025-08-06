import mysql.connector

mydb = mysql.connector.connect(host="localhost", user="root", database = "books", password="123456", auth_plugin="mysql_native_password")


cursor = mydb.cursor()

delete_query = "DELETE FROM books_issued WHERE id = 3"

cursor.execute(delete_query)

mydb.commit()