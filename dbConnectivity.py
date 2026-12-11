import mysql.connector

con=mysql.connector.connect(
    host="localhost",
    username="root",
    password="root",
    database="student"
)
'''if con.is_connected():
    print("db connected...")
else:
    print("db not connected...")'''



cor=con.cursor()
query= """create table student1(id int,name varchar(20),city varchar(30), marks int)"""
query= """insert into student1 values(1,'rahul','nashik',70)"""
cor.execute(query)
con.commit()
print("data inserted successfully")

