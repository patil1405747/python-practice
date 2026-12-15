#Write a Python program to remove duplicate elements from a list without using set().

numbers = [10, 20, 10, 30, 20, 40, 50]
unique=[]
for num in numbers:
    if num not in unique:
        unique.append(num)
print(unique)

# List – Find Second Largest Number
number=[10,50,30,80,60,80]
largest=number[0]
for i in number:
    if i > largest:
        largest=i
print(largest)

#Write a program to find common elements between two sets.

set1={10,20,30,40,50}
set2={30,40,50,60,70}
print(set1&set2)

#Write a program to find elements that are present in the first set but not in the second set.
set1={1,2,3,4,5}
set2={3,4,5,6,7}
print(set1|set2)

#5.Tuple – Find Maximum and Minimum
number = (45, 12, 78, 23, 90, 5)
largest=number[0]
smallest=number[0]
for  i in  number:
    if i > largest:
        largest=i
    if i < smallest:
        smallest-=i
print(largest)
print(smallest)

#dictionary creation
students = { "Rahul": 75, "Amit": 45, "Sneha": 90, "Priya": 65, "Rohit": 55}
print("student name and marks-->")
for name,marks in students.items():
    print(name,":",marks)
topper =max(students,key=students.get)
print("highest scoring student")
print(topper,":",students[topper])
total=sum(students.values())
avg=total/len(students)
print("students averge marks:",avg)
print("how scored more than 60")
for name,marks in students.items():
    if marks>60:
        print(name,":",marks)

# Dictionary – Character Frequency
text = "programming"
frequency={}
for char in text:
    if char in frequency:
        frequency[char]+=1
    else:  
        frequency[char]=1
print(frequency)   



#Employee Management
class employee:
    def __init__(self,emp_id,emp_name,department,salary):
        self.emp_name=emp_name
        self.emp_id=emp_id
        self.department=department
        self.salary=salary

    def dispaly_details(self):
        print("employee id-->",self.emp_id)
        print("employee name-->",self.emp_name)
        print("department-->",self.department)
        print("salary-->",self.salary)
emp=employee(1,'gayatri','data analytics',40000)
emp.dispaly_details() 


#bank account
class bank:
    def __init__(self,account_number,name,balance): 
        self.account_number=account_number
        self.name=name
        self.balance=balance

    def deposite(self,amount):
        if amount>0:
            deposite_amount=self.balance+amount

    def withdraw(self,amount): 
        if amount>0:
          deposite_amount=self.balance+amount
          print("amount deposite successfully")

    def withdraw(self,amount):
        if amount>self.balance:
            withdraw_amt=self.balance.self.balance
            print("amount withdraw successfully")

    def check_balance(self):
        print("account id-->",self.account_number)
        print("holder name-->",self.name)

        print("total_balance-->",self.balance)
bank=bank(103345678,'gayatri',50000)
bank.deposite(30000)
bank.withdraw(2000)
bank.check_balance()



                   