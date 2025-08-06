import mysql.connector

mydb = mysql.connector.connect(host="localhost", user="root", database = "books", password="123456", auth_plugin="mysql_native_password")


cursor = mydb.cursor()

cursor.execute("CREATE TABLE books_issued(id INT, name VARCHAR(40), price DECIMAL(5, 2))")
