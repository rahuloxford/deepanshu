import mysql.connector

mydb = mysql.connector.connect(host="localhost", user="root", database = "books", password="123456", auth_plugin="mysql_native_password")


cursor = mydb.cursor()

update_query = "UPDATE books_issued SET price=price + 5 WHERE price < 15"

cursor.execute(update_query)

mydb.commit()