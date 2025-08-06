import mysql.connector

mydb = mysql.connector.connect(host="localhost", user="root", database = "books", password="123456", auth_plugin="mysql_native_password")


cursor = mydb.cursor()

insert_query = "INSERT INTO books_issued(id, name, price) VALUES (%s, %s, %s)"

data = [
    (2, "To kill a mockingbird", 20.00), 
    (3, "Crime and punishment", 13.49), 
    (4, "Pride and Prejudice", 33.25)
]

cursor.executemany(insert_query, data)

mydb.commit()