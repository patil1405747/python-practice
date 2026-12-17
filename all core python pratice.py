#set methods
#add
a={10,20,30,40,50}
a.add(70)
print(a)

#remove
a={10,20,40,30,50}
a.remove(40)
print(a)

#set operation
#union
a={10,20,30,40}
b={50,60,70,30,20}
print(a|b)

#interaction
a={10,20,30,40}
b={10,20,60,70}
print(a&b)

#difference
a={10,40,30,50}
b={30,40,10,20}
print(a-b)

#symmertic difference
a={"banna","apple","mango"}
b={"banna","cheery","mango"}
print(a^b)

#types of function
print()
print("hello python")

#len()
name="gayatri"
print(len(name))

#type()
a=10
print(type(a))

#min()
num=[10,0,30,40]
print(max(num))

#max()
num=[10,20,30,50]
print(min(num))

#sum()
num=[10,20,30,40]
print(sum(num))

#built in function
#no args and no return  type
def add():
    a=10
    b=20
    print(a+b) 
add()

#with args and no return type
def add(a,b):
    print(a+b)
add(10,20)   

#no args and return type
def add():
    a=10
    b=20
    return a+b
result=add()
print(result)

#no args and no return type
def add (a,b):
    return a+b
print(add(10,20))


#args
def add(*args):
    print(args)
    print(sum(args))
add(10,20,30,40)    

#kwargs
def student(**kwargs):
    print(kwargs)
student(name="gay",city="pune")

#using args and kwargs    
def students(*args,**kwargs):
    print("arguments",args)
    print("keyword args",kwargs)
    student(10,20,30, name="gayatri",age=22)

#variable
#local variable
def student():
    name="gayatri"
    print("name",name)
student() 

#global variable
name="muttu"
def student():
    print("name:",name)
    student()
print(name)  

#constructor
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print("name:",self.name)
        print("age:",self.age)
s=student("rahul",20)
s.display() 

#non constructor
class employee:
    def __init__(self):
      self.emp_id=1
      self.emp_name="rahul"
      self.salary=20000
    def display(self):
        print("emp_id:",self.emp_id)  
        print("emp_name:",self.emp_name)
        print("salary:",self.salary)
e=employee()
e.display()   


#single inheritance
class father:
    def display(self):
        print("father has house")

class child(father):
    def show(self):
        print("child has bike")    
c=child()
c.display()
c.display()

#multiple
class father:
    def house(self):
        print(" father has house")
class mother:
    def gold(self):
        print("mother has gold")
class child(father,mother):
    def education(self): 
        print("child is education")   
c=child()
c.house()
c.gold()
c.education()

#multilevel
class Grandfather:
    def house(self):
        print("Grandfather has a house")


class Father(Grandfather):
    def car(self):
        print("Father has a car")


class Son(Father):
    def bike(self):
        print("Son has a bike")


obj = Son()
obj.house()
obj.car()
obj.bike()

#hierarchical 
class father:
    def property(self):
        print("father has property")

class son(father):
    def bike(self):
        print("son has bike")

class daughter(father):
    def gold(self):
        print("daughter has gold")   

s=son()
s.property()
s.bike()

d=daughter()
d.property()
d.gold()

#hybrid
class A:
    def show1(self):
        print("class A")
class B(A):
    def show2(self):
        print("class B") 
class C(A):
    def show3(self):
        print("class C")
class D(B,C):
    def show4(self):
        print("class D")
D=D()
D.show1() 
D.show3()
D.show4()

#encapsulation
#public memebers
class student:
    name="rahul"
s1=student()
print(s1.name)

#protected
class student:
  _name="rahul"
s=student()
print(s._name)

#private
class student:
    def __init__(self):
        self.__marks=90
    def show__marks(self):
        print(self.__marks)
s=student()
s.show__marks() 

#polysorisam
#method overloading
class calculation:
    def add(self,*args):
        total=0
        for i in args:
            total=i
        print("total:",total)
c=calculation()        
c.add(20,30,10)
c.add(10,20)
c.add(5,10)     

#method overriding
class father:
    def property(self):
        print("father has house")

class son(father):
    def property(self):
        print("son has car")

obj=son()
obj.property()
                           

#duck typing
class Dog:
   def sound(self):
        print("Dog barks")
class Cat:
    def sound(self):
        print("Cat meows")
def animal_sound(animal):
        animal.sound()
d = Dog()
c = Cat()

animal_sound(d)
animal_sound(c)



#operator overloading
class student:
    def __init__(self,marks):
        self.marks=marks
    def __add(self,other):
        return self.marks+other.marks
s1=student(80)
s2=student(90)
print(s1 + s2)

#abstract method
from abc import ABC,abstractmethod
class animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class dog(animal):
    def sound(self):
        print("cat meows")
d=dog()
d.sound()
