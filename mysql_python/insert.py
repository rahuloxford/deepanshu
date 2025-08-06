import mysql.connector

mydb = mysql.connector.connect(host="localhost", user="root", database = "books", password="123456", auth_plugin="mysql_native_password")


cursor = mydb.cursor()

insert_query = "INSERT INTO books_issued(id, name, price) VALUES (%s, %s, %s)"
data = (1, "Atomic Habits", 14.99)

cursor.execute(insert_query, data)

mydb.commit()