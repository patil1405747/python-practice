#polymorphism
#method overriding
class animal:
    def sound(self):
        print("eating")

class dog(animal):
    def sound(self):
        print("bark")

class cat(animal):
    def sound(self):
        print("mewo")

a=animal()
d=dog()
c=cat()
a.sound()
d.sound()
c.sound()

#
class vehicle:
    def start(self):
        print("vehicle start")
class car():
    def stop(self):
        print("car stop")
class bike():
    def start(self):
        print("bike start")
v=vehicle()
c=car()
b=bike()
v.start()
c.stop()
b.start()        
        
#class and object
class student:
    def __init__(self,name,age,course):
        self.name=name
        self.age=age
        self.course=course
    def display(self):
        print("name:",self.name)
        print("age:",self.age)
        print("course:",self.course)
s=student("gayatri",20,"python")
s.display()  

#non paramter constructor
class student:
    def __init__(self):
        self.name="gayatri"
        self.age=20
        self.course="python"
    def display(self):
        print("name:",self.name)
        print("age:",self.age)
        print("course:",self.course)
s=student()
s.display() 

#employee
class employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary
    def __init__    


    
