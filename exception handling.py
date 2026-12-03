#try
try:
    a=10/0
except:
    print("error occurred")  

#zerodivision 
try:
    a=10/0
except ZeroDivisionError:
    print("cannot divide by zero")

#value error
try:
    num=int("hello")
except ValueError:
    print("invaild value")     

#index error
try:
    a=[10,20,30]
    print(a[5])
except IndexError:
    print("Index not found")    

#type error
try:
    print(10 +"hello")
except TypeError:
    print("Invaild date type") 

#finally
try:
    print(10/2)
except:
    print("error")
finally:
    print("program completed")   

#user input
try:
    age=int(input("enter age:"))
finally:
    print("thanku you")    

#name error
try:
   print("student")   
except NameError:
   print("this variable not found")
