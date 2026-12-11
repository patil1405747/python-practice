import mysql.connector
class employee_info:
    con = mysql.connector.connect(
        host="localhost",
        username="root",
        password="root",
        database="batch1342"
    )

    def insertdata(self):
        cur=self.con.cursor()
        cur.execute("insert into employee(id,name,salary,dept)values(%s,%s,%s,%s)",(126,'harsh',5000,'ML'))
        self.con.commit()
        print("inserted...!")
        

    def deletedata(self):
        cur=self.con.cursor()
        cur.execute("delete from employee where id = %s",(125,))
        self.con.commit()
        print("deleted...!")
        
    def updatedata(self):
        cur=self.con.cursor()
        cur.execute("update employee set salary =%s, dept=%s  where id = %s",(6000,'Gen AI',126))
        self.con.commit()
        print("updated...!")
        


    def getalldata(self):
     cur = self.con.cursor(buffered=True)
     cur.execute("SELECT * FROM employee")
     record = cur.fetchall()
     for r in record:
        print(r)


    def getsinglealldata(self):
        cur = self.con.cursor(buffered=True)
        cur.execute(
            "SELECT * FROM employee WHERE id=%s", (125,)
        )
        data = cur.fetchone()
        print(data)
        cur.close()



     
emp=employee_info()
emp.insertdata()
emp.deletedata()
emp.updatedata()
emp.getalldata()
emp.getsinglealldata()