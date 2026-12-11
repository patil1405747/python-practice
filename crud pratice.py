import mysql.connector
class employee_info:
  def insertdata(self):
   self.con=mysql.connector.connect(
     host="localhost",
     username="root",
     password="root",
     database="batch1342")

   cur=self.con.cursor()
   id=int(input("enter id:"))
   name=(input("enter name:"))
   
   salary=int(input("enter salary:"))
   dept=(input("enter dept:"))
   cur.execute("INSERT INTO employee (id,name,salary,dept) values (%s,%s,%s,%s)",(id,name,salary,dept))
   self.con.commit()
   print("data inserted successfully")
   

emp=employee_info()
emp.insertdata()