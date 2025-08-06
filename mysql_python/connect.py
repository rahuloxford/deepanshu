import mysql.connector

mydb = mysql.connector.connect(host="localhost", user="root", password="123456", auth_plugin="mysql_native_password")


if (mydb.is_connected()):
    print("Connected successfully")
else:
    print("Could not connect")
