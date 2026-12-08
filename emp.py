class employee():
    def emp_details(self):
        self.name="gayatri"
        self.age=20
        self.salary=40000
        self.department="python"

    def display(self):
        print("employeename-->",self.name)
        print("age-->",self.age)
        print("salary-->",self.salary)
        print("department-->",self.department)    

    def bonus(self):
        b=self.salary*10/100
        print("bonus-->",b)

